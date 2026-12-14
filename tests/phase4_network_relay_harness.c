#define main phase4_relay_program_main
#include "../scripts/phase4_network_relay.c"
#undef main

#include <sys/socket.h>

static int read_stdin(unsigned char *buffer, size_t capacity, size_t *length) {
    *length = 0;
    while (*length < capacity) {
        ssize_t count = read(STDIN_FILENO, buffer + *length, capacity - *length);
        if (count < 0 && errno == EINTR) {
            continue;
        }
        if (count < 0) {
            return -1;
        }
        if (count == 0) {
            return 0;
        }
        *length += (size_t)count;
    }
    return -1;
}

int main(int argc, char **argv) {
    if (argc != 2 || (strcmp(argv[1], "open") != 0 && strcmp(argv[1], "closed") != 0 &&
                      strcmp(argv[1], "parse") != 0 && strcmp(argv[1], "response") != 0)) {
        return 64;
    }
    signal(SIGPIPE, SIG_IGN);
    unsigned char input[8192];
    size_t input_length = 0;
    if (read_stdin(input, sizeof(input), &input_length) < 0) {
        return 65;
    }
    if (strcmp(argv[1], "parse") == 0) {
        size_t frame_length = 0;
        int result = parse_request_frame_length(input, input_length, 4096, &frame_length);
        printf("result=%d frame=%zu input=%zu\n", result, frame_length, input_length);
        return 0;
    }
    if (strcmp(argv[1], "response") == 0) {
        int bridge[2];
        int client[2];
        if (socketpair(AF_UNIX, SOCK_STREAM, 0, bridge) < 0 ||
            socketpair(AF_UNIX, SOCK_STREAM, 0, client) < 0 ||
            write_all(bridge[0], input, input_length) < 0) {
            return 65;
        }
        close(bridge[0]);
        int result = receive_one_response(bridge[1], client[1], 4096);
        int flags = fcntl(client[0], F_GETFL);
        unsigned char published[8192];
        ssize_t published_length = -2;
        if (flags >= 0 && fcntl(client[0], F_SETFL, flags | O_NONBLOCK) >= 0) {
            published_length = read(client[0], published, sizeof(published));
            if (published_length < 0 && (errno == EAGAIN || errno == EWOULDBLOCK)) {
                published_length = 0;
            }
        }
        int exact = 0;
        if (input_length >= 12 && memcmp(input, response_envelope_magic, 8) == 0) {
            uint32_t encoded_length = 0;
            memcpy(&encoded_length, input + 8, sizeof(encoded_length));
            size_t declared = (size_t)ntohl(encoded_length);
            exact = result == 0 && declared > 0 && published_length >= 0 &&
                    (size_t)published_length == declared &&
                    input_length == declared + 12 &&
                    memcmp(published, input + 12, declared) == 0;
        }
        printf("result=%d published=%zd exact=%d\n", result, published_length, exact);
        close(bridge[1]);
        close(client[0]);
        close(client[1]);
        return 0;
    }
    int client[2];
    int bridge[2];
    if (socketpair(AF_UNIX, SOCK_STREAM, 0, client) < 0 ||
        socketpair(AF_UNIX, SOCK_STREAM, 0, bridge) < 0 ||
        write_all(client[0], input, input_length) < 0) {
        return 65;
    }
    if (strcmp(argv[1], "closed") == 0) {
        (void)shutdown(client[0], SHUT_WR);
    }

    size_t total = 0;
    int result = receive_one_request(client[1], bridge[0], 4096, &total);
    int late_errno = 0;
    ssize_t late_write = -2;
    if (result == 0) {
        late_write = write(client[0], "LATE", 4);
        late_errno = errno;
    }

    unsigned char forwarded[8192];
    size_t forwarded_length = 0;
    int envelope_valid = 0;
    size_t expected_length = result == 0 ? input_length + 12 : sizeof(forwarded);
    int flags = fcntl(bridge[1], F_GETFL);
    if (result != 0 && flags >= 0) {
        fcntl(bridge[1], F_SETFL, flags | O_NONBLOCK);
        expected_length = 0;
    }
    while (forwarded_length < expected_length) {
        ssize_t count = read(
            bridge[1], forwarded + forwarded_length, sizeof(forwarded) - forwarded_length
        );
        if (count < 0 && errno == EINTR) {
            continue;
        }
        if (count < 0) {
            return 65;
        }
        if (count == 0) {
            break;
        }
        forwarded_length += (size_t)count;
    }
    ssize_t second_envelope_bytes = -2;
    if (flags >= 0 && fcntl(bridge[1], F_SETFL, flags | O_NONBLOCK) >= 0) {
        unsigned char probe[16];
        second_envelope_bytes = read(bridge[1], probe, sizeof(probe));
        if (second_envelope_bytes < 0 && (errno == EAGAIN || errno == EWOULDBLOCK)) {
            second_envelope_bytes = 0;
        }
    }

    if (forwarded_length == input_length + 12 &&
        memcmp(forwarded, request_envelope_magic, 8) == 0) {
        uint32_t encoded_length = 0;
        memcpy(&encoded_length, forwarded + 8, sizeof(encoded_length));
        envelope_valid = ntohl(encoded_length) == input_length &&
                         memcmp(forwarded + 12, input, input_length) == 0;
    }
    printf(
        "result=%d total=%zu forwarded=%zu envelope_valid=%d second=%zd late_write=%zd late_errno=%d\n",
        result,
        total,
        forwarded_length,
        envelope_valid,
        second_envelope_bytes,
        late_write,
        late_errno
    );
    close(client[0]);
    close(client[1]);
    close(bridge[0]);
    close(bridge[1]);
    return 0;
}
