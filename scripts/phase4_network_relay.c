#define _GNU_SOURCE

#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <linux/if.h>
#include <linux/capability.h>
#include <poll.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <sys/prctl.h>
#include <sys/socket.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

enum {
    EXIT_USAGE = 64,
    EXIT_SETUP = 65,
    EXIT_RELAY = 66,
    EXIT_RETRY = 86,
    MAX_REQUEST_HEADERS = 64,
    MAX_REQUEST_HEADER_BYTES = 32768,
};

static const unsigned char request_envelope_magic[8] = {'D', '4', 'P', '4', 'R', 'E', 'Q', '1'};
static const unsigned char response_envelope_magic[8] = {'D', '4', 'P', '4', 'R', 'S', 'P', '1'};

static pid_t child_pid = -1;

static void terminate_child(int signal_number) {
    (void)signal_number;
    if (child_pid > 0) {
        kill(child_pid, SIGKILL);
    }
}

static void timeout_child(int signal_number) {
    (void)signal_number;
    if (child_pid > 0) {
        kill(child_pid, SIGKILL);
    }
    _exit(124);
}

static int parse_number(const char *value, int minimum, int maximum) {
    char *end = NULL;
    errno = 0;
    long parsed = strtol(value, &end, 10);
    if (errno != 0 || end == value || *end != '\0' || parsed < minimum || parsed > maximum) {
        return -1;
    }
    return (int)parsed;
}

static int set_cloexec(int fd) {
    int flags = fcntl(fd, F_GETFD);
    if (flags < 0) {
        return -1;
    }
    return fcntl(fd, F_SETFD, flags | FD_CLOEXEC);
}

static int drop_all_capabilities(void) {
    struct __user_cap_header_struct header;
    struct __user_cap_data_struct data[2];
    memset(&header, 0, sizeof(header));
    memset(data, 0, sizeof(data));
    header.version = _LINUX_CAPABILITY_VERSION_3;
    header.pid = 0;
    if (syscall(SYS_capset, &header, data) < 0) {
        return -1;
    }
    return prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
}

static int bring_up_loopback(void) {
    int fd = socket(AF_INET, SOCK_DGRAM | SOCK_CLOEXEC, 0);
    if (fd < 0) {
        return -1;
    }
    struct ifreq request;
    memset(&request, 0, sizeof(request));
    memcpy(request.ifr_name, "lo", 3);
    if (ioctl(fd, SIOCGIFFLAGS, &request) < 0) {
        close(fd);
        return -1;
    }
    if ((request.ifr_flags & (IFF_UP | IFF_RUNNING)) == (IFF_UP | IFF_RUNNING)) {
        close(fd);
        return 0;
    }
    request.ifr_flags |= IFF_UP | IFF_RUNNING;
    int result = ioctl(fd, SIOCSIFFLAGS, &request);
    close(fd);
    return result;
}

static int verify_proc_interfaces(void) {
    FILE *stream = fopen("/proc/net/dev", "r");
    if (stream == NULL) {
        return -1;
    }
    char line[512];
    int line_number = 0;
    int loopback_seen = 0;
    while (fgets(line, sizeof(line), stream) != NULL) {
        line_number++;
        if (line_number <= 2) {
            continue;
        }
        char *colon = strchr(line, ':');
        if (colon == NULL) {
            fclose(stream);
            return -1;
        }
        *colon = '\0';
        char *name = line;
        while (*name == ' ' || *name == '\t') {
            name++;
        }
        char *end = colon - 1;
        while (end >= name && (*end == ' ' || *end == '\t')) {
            *end-- = '\0';
        }
        if (strcmp(name, "lo") != 0) {
            fclose(stream);
            return -1;
        }
        loopback_seen = 1;
    }
    int close_result = fclose(stream);
    return loopback_seen && close_result == 0 ? 0 : -1;
}

static int verify_proc_routes(void) {
    FILE *stream = fopen("/proc/net/route", "r");
    if (stream == NULL) {
        return -1;
    }
    char line[512];
    int line_number = 0;
    while (fgets(line, sizeof(line), stream) != NULL) {
        line_number++;
        if (line_number == 1) {
            continue;
        }
        char interface_name[IFNAMSIZ];
        char destination[16];
        if (sscanf(line, "%15s %15s", interface_name, destination) != 2) {
            fclose(stream);
            return -1;
        }
        if (strcmp(interface_name, "lo") != 0 || strcmp(destination, "00000000") == 0) {
            fclose(stream);
            return -1;
        }
    }
    return fclose(stream);
}

static int verify_external_tcp_blocked(void) {
    int fd = socket(AF_INET, SOCK_STREAM | SOCK_CLOEXEC | SOCK_NONBLOCK, 0);
    if (fd < 0) {
        return -1;
    }
    struct sockaddr_in address;
    memset(&address, 0, sizeof(address));
    address.sin_family = AF_INET;
    address.sin_port = htons(443);
    if (inet_pton(AF_INET, "198.51.100.1", &address.sin_addr) != 1) {
        close(fd);
        return -1;
    }
    errno = 0;
    int result = connect(fd, (struct sockaddr *)&address, sizeof(address));
    int saved_errno = errno;
    close(fd);
    if (result == 0 || saved_errno == EINPROGRESS || saved_errno == EALREADY) {
        return -1;
    }
    return saved_errno == ENETUNREACH || saved_errno == EHOSTUNREACH || saved_errno == ENETDOWN
               ? 0
               : -1;
}

static int verify_external_udp_blocked(void) {
    int fd = socket(AF_INET, SOCK_DGRAM | SOCK_CLOEXEC, 0);
    if (fd < 0) {
        return -1;
    }
    struct sockaddr_in address;
    memset(&address, 0, sizeof(address));
    address.sin_family = AF_INET;
    address.sin_port = htons(53);
    if (inet_pton(AF_INET, "1.1.1.1", &address.sin_addr) != 1) {
        close(fd);
        return -1;
    }
    errno = 0;
    int result = connect(fd, (struct sockaddr *)&address, sizeof(address));
    int saved_errno = errno;
    close(fd);
    if (result == 0) {
        return -1;
    }
    return saved_errno == ENETUNREACH || saved_errno == EHOSTUNREACH || saved_errno == ENETDOWN
               ? 0
               : -1;
}

static int verify_dns_unavailable(void) {
    const char *resolver_paths[] = {
        "/etc/resolv.conf",
        "/etc/hosts",
        "/etc/nsswitch.conf",
    };
    size_t path_count = sizeof(resolver_paths) / sizeof(resolver_paths[0]);
    for (size_t index = 0; index < path_count; index++) {
        errno = 0;
        if (access(resolver_paths[index], F_OK) == 0 || errno != ENOENT) {
            return -1;
        }
    }
    return verify_external_udp_blocked();
}

static int verify_isolation(void) {
    const char *forbidden_paths[] = {
        "/home",
        "/usr",
        "/etc",
        "/root",
        "/home/chakwong/python/DynareMCP",
    };
    size_t path_count = sizeof(forbidden_paths) / sizeof(forbidden_paths[0]);
    for (size_t index = 0; index < path_count; index++) {
        errno = 0;
        if (access(forbidden_paths[index], F_OK) == 0 || errno != ENOENT) {
            return -1;
        }
    }
    return verify_proc_interfaces() == 0 && verify_proc_routes() == 0 &&
                   verify_external_tcp_blocked() == 0 && verify_dns_unavailable() == 0
               ? 0
               : -1;
}

static int create_listener(int port) {
    int fd = socket(AF_INET, SOCK_STREAM | SOCK_CLOEXEC, 0);
    if (fd < 0) {
        return -1;
    }
    int enabled = 1;
    if (setsockopt(fd, SOL_SOCKET, SO_REUSEADDR, &enabled, sizeof(enabled)) < 0) {
        close(fd);
        return -1;
    }
    struct sockaddr_in address;
    memset(&address, 0, sizeof(address));
    address.sin_family = AF_INET;
    address.sin_port = htons((uint16_t)port);
    address.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (bind(fd, (struct sockaddr *)&address, sizeof(address)) < 0 || listen(fd, 2) < 0) {
        close(fd);
        return -1;
    }
    return fd;
}

static int write_all(int fd, const unsigned char *buffer, size_t length) {
    size_t offset = 0;
    while (offset < length) {
        ssize_t written = write(fd, buffer + offset, length - offset);
        if (written < 0 && errno == EINTR) {
            continue;
        }
        if (written <= 0) {
            return -1;
        }
        offset += (size_t)written;
    }
    return 0;
}

static int read_exact(int fd, unsigned char *buffer, size_t length) {
    size_t offset = 0;
    while (offset < length) {
        ssize_t count = read(fd, buffer + offset, length - offset);
        if (count < 0 && errno == EINTR) {
            continue;
        }
        if (count <= 0) {
            return -1;
        }
        offset += (size_t)count;
    }
    return 0;
}

static int ascii_equal_casefold(
    const unsigned char *left, size_t left_length, const char *right
) {
    size_t right_length = strlen(right);
    if (left_length != right_length) {
        return 0;
    }
    for (size_t index = 0; index < left_length; index++) {
        unsigned char value = left[index];
        if (value >= 'A' && value <= 'Z') {
            value = (unsigned char)(value + ('a' - 'A'));
        }
        if (value != (unsigned char)right[index]) {
            return 0;
        }
    }
    return 1;
}

static int is_header_name_byte(unsigned char value) {
    return (value >= '0' && value <= '9') || (value >= 'A' && value <= 'Z') ||
           (value >= 'a' && value <= 'z') || strchr("!#$%&'*+-.^_`|~", value) != NULL;
}

static ssize_t find_header_end(const unsigned char *buffer, size_t length) {
    if (length < 4) {
        return -1;
    }
    for (size_t index = 0; index + 3 < length; index++) {
        if (buffer[index] == '\r' && buffer[index + 1] == '\n' &&
            buffer[index + 2] == '\r' && buffer[index + 3] == '\n') {
            return (ssize_t)(index + 4);
        }
    }
    return -1;
}

static int parse_request_frame_length(
    const unsigned char *buffer, size_t length, size_t request_limit, size_t *frame_length
) {
    ssize_t header_end_result = find_header_end(buffer, length);
    if (header_end_result < 0) {
        return length >= MAX_REQUEST_HEADER_BYTES ? -1 : 0;
    }
    size_t header_end = (size_t)header_end_result;
    if (header_end > MAX_REQUEST_HEADER_BYTES) {
        return -1;
    }
    for (size_t index = 0; index < header_end; index++) {
        if (buffer[index] == '\0' || buffer[index] > 126 ||
            (buffer[index] < 32 && buffer[index] != '\r' && buffer[index] != '\n')) {
            return -1;
        }
        if (buffer[index] == '\n' && (index == 0 || buffer[index - 1] != '\r')) {
            return -1;
        }
        if (buffer[index] == '\r' &&
            (index + 1 >= header_end || buffer[index + 1] != '\n')) {
            return -1;
        }
    }

    static const char request_line[] = "POST /v1/responses HTTP/1.1";
    size_t request_line_length = sizeof(request_line) - 1;
    if (header_end < request_line_length + 4 ||
        memcmp(buffer, request_line, request_line_length) != 0 ||
        buffer[request_line_length] != '\r' || buffer[request_line_length + 1] != '\n') {
        return -1;
    }

    size_t name_offsets[MAX_REQUEST_HEADERS];
    size_t name_lengths[MAX_REQUEST_HEADERS];
    size_t header_count = 0;
    size_t content_length = 0;
    int content_length_seen = 0;
    size_t cursor = request_line_length + 2;
    while (cursor + 2 < header_end) {
        size_t line_end = cursor;
        while (line_end + 1 < header_end &&
               !(buffer[line_end] == '\r' && buffer[line_end + 1] == '\n')) {
            line_end++;
        }
        if (line_end + 1 >= header_end || line_end == cursor || header_count >= MAX_REQUEST_HEADERS) {
            return -1;
        }
        size_t colon = cursor;
        while (colon < line_end && buffer[colon] != ':') {
            colon++;
        }
        if (colon == cursor || colon == line_end) {
            return -1;
        }
        for (size_t index = cursor; index < colon; index++) {
            if (!is_header_name_byte(buffer[index])) {
                return -1;
            }
        }
        size_t name_length = colon - cursor;
        for (size_t index = 0; index < header_count; index++) {
            if (name_lengths[index] == name_length) {
                int same = 1;
                for (size_t byte = 0; byte < name_length; byte++) {
                    unsigned char left = buffer[name_offsets[index] + byte];
                    unsigned char right = buffer[cursor + byte];
                    if (left >= 'A' && left <= 'Z') {
                        left = (unsigned char)(left + ('a' - 'A'));
                    }
                    if (right >= 'A' && right <= 'Z') {
                        right = (unsigned char)(right + ('a' - 'A'));
                    }
                    if (left != right) {
                        same = 0;
                        break;
                    }
                }
                if (same) {
                    return -1;
                }
            }
        }
        name_offsets[header_count] = cursor;
        name_lengths[header_count] = name_length;
        header_count++;

        size_t value_start = colon + 1;
        if (value_start < line_end && buffer[value_start] == ' ') {
            value_start++;
        }
        if (value_start == line_end || buffer[value_start] == ' ' || buffer[value_start] == '\t') {
            return -1;
        }
        for (size_t index = value_start; index < line_end; index++) {
            if (buffer[index] < 32 || buffer[index] > 126) {
                return -1;
            }
        }
        if (ascii_equal_casefold(buffer + cursor, name_length, "transfer-encoding")) {
            return -1;
        }
        if (ascii_equal_casefold(buffer + cursor, name_length, "content-length")) {
            content_length_seen = 1;
            for (size_t index = value_start; index < line_end; index++) {
                unsigned char digit = buffer[index];
                if (digit < '0' || digit > '9' ||
                    (index == value_start && digit == '0')) {
                    return -1;
                }
                size_t numeric = (size_t)(digit - '0');
                if (content_length > (request_limit - numeric) / 10) {
                    return -1;
                }
                content_length = content_length * 10 + numeric;
            }
            if (content_length == 0) {
                return -1;
            }
        }
        cursor = line_end + 2;
    }
    if (cursor != header_end - 2 || !content_length_seen || header_end >= request_limit ||
        content_length > request_limit - header_end) {
        return -1;
    }
    *frame_length = header_end + content_length;
    if (length > *frame_length) {
        return -1;
    }
    return length == *frame_length ? 1 : 0;
}

static int receive_one_request(
    int client_fd, int bridge_fd, size_t request_limit, size_t *total
) {
    unsigned char *request = malloc(request_limit + 1);
    if (request == NULL) {
        return -1;
    }
    size_t length = 0;
    size_t frame_length = 0;
    int status = 0;
    while (status == 0) {
        if (length >= request_limit + 1) {
            free(request);
            return -1;
        }
        ssize_t count = read(client_fd, request + length, request_limit + 1 - length);
        if (count < 0 && errno == EINTR) {
            continue;
        }
        if (count <= 0) {
            free(request);
            return -1;
        }
        length += (size_t)count;
        status = parse_request_frame_length(request, length, request_limit, &frame_length);
    }
    uint32_t network_length = htonl((uint32_t)length);
    if (status < 0 || length != frame_length ||
        write_all(bridge_fd, request_envelope_magic, sizeof(request_envelope_magic)) < 0 ||
        write_all(bridge_fd, (const unsigned char *)&network_length, sizeof(network_length)) < 0 ||
        write_all(bridge_fd, request, length) < 0) {
        free(request);
        return -1;
    }
    (void)shutdown(client_fd, SHUT_RD);
    *total += length;
    free(request);
    return 0;
}

static int receive_one_response(int bridge_fd, int client_fd, size_t response_limit) {
    unsigned char envelope_header[12];
    if (read_exact(bridge_fd, envelope_header, sizeof(envelope_header)) < 0 ||
        memcmp(envelope_header, response_envelope_magic, 8) != 0) {
        return -1;
    }
    uint32_t encoded_length = 0;
    memcpy(&encoded_length, envelope_header + 8, sizeof(encoded_length));
    size_t response_length = (size_t)ntohl(encoded_length);
    if (response_length == 0 || response_length > response_limit) {
        return -1;
    }
    unsigned char *response = malloc(response_length);
    if (response == NULL) {
        return -1;
    }
    if (read_exact(bridge_fd, response, response_length) < 0) {
        free(response);
        return -1;
    }
    int bridge_flags = fcntl(bridge_fd, F_GETFL);
    if (bridge_flags < 0 || fcntl(bridge_fd, F_SETFL, bridge_flags | O_NONBLOCK) < 0) {
        free(response);
        return -1;
    }
    unsigned char surplus = 0;
    ssize_t surplus_count = read(bridge_fd, &surplus, 1);
    if (surplus_count > 0 ||
        (surplus_count < 0 && errno != EAGAIN && errno != EWOULDBLOCK) ||
        write_all(client_fd, response, response_length) < 0) {
        free(response);
        return -1;
    }
    free(response);
    return 0;
}

static int relay_once(
    int client_fd, int bridge_fd, size_t byte_limit, size_t request_limit
) {
    size_t total = 0;
    if (receive_one_request(client_fd, bridge_fd, request_limit, &total) < 0 ||
        total > byte_limit ||
        receive_one_response(bridge_fd, client_fd, byte_limit - total) < 0) {
        return -1;
    }
    (void)shutdown(client_fd, SHUT_WR);
    return 0;
}

static int child_exit_code(int status) {
    if (WIFEXITED(status)) {
        return WEXITSTATUS(status);
    }
    if (WIFSIGNALED(status)) {
        return 128 + WTERMSIG(status);
    }
    return EXIT_SETUP;
}

int main(int argc, char **argv) {
    if (argc < 7) {
        return EXIT_USAGE;
    }
    int bridge_fd = STDIN_FILENO;
    int port = parse_number(argv[1], 1024, 65535);
    int timeout_seconds = parse_number(argv[2], 1, 3600);
    int byte_limit = parse_number(argv[3], 1024, 134217728);
    int request_limit = parse_number(argv[4], 1024, 134217728);
    const char *prompt_path = argv[5];
    if (port < 0 || timeout_seconds < 0 || byte_limit < 0 || request_limit < 0 ||
        request_limit > byte_limit || prompt_path[0] != '/') {
        return EXIT_USAGE;
    }
    if (prctl(PR_SET_PDEATHSIG, SIGKILL) < 0) {
        dprintf(STDERR_FILENO, "phase4_relay_setup:pdeathsig:%d\n", errno);
        return EXIT_SETUP;
    }
    if (bring_up_loopback() < 0) {
        dprintf(STDERR_FILENO, "phase4_relay_setup:loopback:%d\n", errno);
        return EXIT_SETUP;
    }
    if (verify_isolation() < 0) {
        dprintf(STDERR_FILENO, "phase4_relay_setup:isolation:%d\n", errno);
        return EXIT_SETUP;
    }
    int listener_fd = create_listener(port);
    if (listener_fd < 0) {
        dprintf(STDERR_FILENO, "phase4_relay_setup:listener:%d\n", errno);
        return EXIT_SETUP;
    }
    if (set_cloexec(bridge_fd) < 0) {
        dprintf(STDERR_FILENO, "phase4_relay_setup:bridge_cloexec:%d\n", errno);
        return EXIT_SETUP;
    }

    struct sigaction action;
    memset(&action, 0, sizeof(action));
    action.sa_handler = terminate_child;
    sigemptyset(&action.sa_mask);
    sigaction(SIGTERM, &action, NULL);
    sigaction(SIGINT, &action, NULL);
    sigaction(SIGHUP, &action, NULL);
    action.sa_handler = timeout_child;
    sigaction(SIGALRM, &action, NULL);
    alarm((unsigned int)timeout_seconds);

    child_pid = fork();
    if (child_pid < 0) {
        return EXIT_SETUP;
    }
    if (child_pid == 0) {
        if (prctl(PR_SET_PDEATHSIG, SIGKILL) < 0 || getppid() == 1) {
            _exit(EXIT_SETUP);
        }
        close(listener_fd);
        int prompt_fd = open(prompt_path, O_RDONLY | O_NOFOLLOW | O_CLOEXEC);
        if (prompt_fd < 0 || dup2(prompt_fd, STDIN_FILENO) < 0) {
            _exit(EXIT_SETUP);
        }
        if (prompt_fd != STDIN_FILENO) {
            close(prompt_fd);
        }
        if (drop_all_capabilities() < 0) {
            _exit(EXIT_SETUP);
        }
        execv(argv[6], &argv[6]);
        _exit(127);
    }

    int first_client = -1;
    int child_status = 0;
    for (;;) {
        struct pollfd descriptor = {.fd = listener_fd, .events = POLLIN};
        int ready = poll(&descriptor, 1, 100);
        if (ready < 0 && errno == EINTR) {
            continue;
        }
        if (ready < 0) {
            terminate_child(SIGKILL);
            waitpid(child_pid, &child_status, 0);
            return EXIT_SETUP;
        }
        if (ready > 0 && (descriptor.revents & POLLIN)) {
            first_client = accept4(listener_fd, NULL, NULL, SOCK_CLOEXEC);
            break;
        }
        pid_t waited = waitpid(child_pid, &child_status, WNOHANG);
        if (waited == child_pid) {
            close(listener_fd);
            close(bridge_fd);
            return child_exit_code(child_status);
        }
    }
    if (first_client < 0 ||
        relay_once(first_client, bridge_fd, (size_t)byte_limit, (size_t)request_limit) < 0) {
        close(first_client);
        close(listener_fd);
        close(bridge_fd);
        terminate_child(SIGKILL);
        waitpid(child_pid, &child_status, 0);
        return EXIT_RELAY;
    }
    close(first_client);
    close(bridge_fd);

    for (;;) {
        pid_t waited = waitpid(child_pid, &child_status, WNOHANG);
        if (waited == child_pid) {
            close(listener_fd);
            return child_exit_code(child_status);
        }
        if (waited < 0) {
            close(listener_fd);
            return EXIT_SETUP;
        }
        struct pollfd descriptor = {.fd = listener_fd, .events = POLLIN};
        int ready = poll(&descriptor, 1, 100);
        if (ready < 0 && errno == EINTR) {
            continue;
        }
        if (ready < 0) {
            terminate_child(SIGKILL);
            waitpid(child_pid, &child_status, 0);
            close(listener_fd);
            return EXIT_SETUP;
        }
        if (ready > 0 && (descriptor.revents & POLLIN)) {
            int retry_fd = accept4(listener_fd, NULL, NULL, SOCK_CLOEXEC);
            if (retry_fd >= 0) {
                close(retry_fd);
            }
            terminate_child(SIGKILL);
            waitpid(child_pid, &child_status, 0);
            close(listener_fd);
            return EXIT_RETRY;
        }
    }
}
