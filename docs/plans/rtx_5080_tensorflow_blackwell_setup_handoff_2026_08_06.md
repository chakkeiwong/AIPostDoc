# TensorFlow on RTX 5080 (Blackwell): working-machine reconstruction and handoff

**Date:** 2026-08-06
**Purpose:** Give the agent on the RTX 5080 machine a reproducible path based on
the Blackwell TensorFlow installation that is actually working on this machine.

## Short answer

This machine did **not** end up using a normal TensorFlow release wheel. It uses
a custom CPython 3.11 wheel built from Igor Bogdanov's Blackwell-enabled
TensorFlow fork:

```text
TensorFlow:       2.20.0.dev0+selfbuilt
Source:           https://github.com/isbogdanov/tensorflow.git
Source commit:    ab2ab9d0b6f8fbbd686340670ee8572fb9ed8cb9
Python:           3.11.15
CUDA at build:    hermetic CUDA 12.8.1 (confirmed by installed TF metadata)
cuDNN setting:    9.8.0 in retained setup records; TF reports only major 9
Compiler:         LLVM/Clang 20.1.0
Bazel:            7.4.1 through Bazelisk
GPU target:       compute_120 (consumer Blackwell, compute capability 12.0)
Wheel:            tensorflow-2.20.0.dev0+selfbuilt-cp311-cp311-linux_x86_64.whl
Wheel SHA-256:     d8c1b5a8bc50a53bd9a7d9a36bea68dd4ad03cc0c3543168155e3c9e4fdf6ee1
Wheel size:        558,663,416 bytes
```

The source machine has an RTX 5070 Ti Laptop GPU with compute capability 12.0.
The RTX 5080 is the same `sm_120`/compute 12.0 target, so the GPU architecture
setting transfers directly. The safest order is:

1. Try the already-built wheel in a fresh Python 3.11 environment.
2. Run both an eager GPU canary and an XLA `jit_compile=True` canary.
3. Rebuild the pinned fork only if the wheel cannot be transferred or is ABI
   incompatible with the other machine.

Do not begin by repeatedly rebuilding stock TensorFlow. The official
TensorFlow 2.21.0 `.bazelrc`, inspected on 2026-08-06, defaults to CUDA 12.5.1,
cuDNN 9.3.0, and `sm_60,sm_70,sm_80,sm_89,compute_90`; it does not explicitly
target `compute_120`. A stock wheel may improve later, but it is not equivalent
to the known-working wheel until the XLA canary below passes.

## What was observed on this machine

These are reconstructed facts, not a proposed clean-room configuration.

| Item | Observed evidence |
|---|---|
| OS | WSL2, Ubuntu 22.04.5 LTS, x86-64 |
| Current GPU/driver | RTX 5070 Ti Laptop, driver 591.97, compute capability 12.0 |
| Environment creation | `conda create -n tfgpu python=3.11 -y` on 2026-03-31 |
| Installed Python | 3.11.15 |
| TensorFlow provenance | Installed wheel metadata points to `/home/chakwong/tf_blackwell_build/tensorflow-2.20.0.dev0+selfbuilt-cp311-cp311-linux_x86_64.whl` |
| Source provenance | Fork commit `ab2ab9d0...`, whose commit message says it added `compute_120` and was buildable for RTX 5090 with CUDA 12.8.1 |
| Retained Bazel configuration | `HERMETIC_CUDA_VERSION=12.8.1`, `HERMETIC_CUDNN_VERSION=9.8.0`, `HERMETIC_CUDA_COMPUTE_CAPABILITIES=compute_120`, `cuda_clang` |
| TensorFlow build report | CUDA build; CUDA 12.8.1; capabilities `sm_60`, `sm_70`, `sm_80`, `sm_89`, `compute_90`, `compute_120` |
| Trusted runtime test | GPU visible; eager matmul ran on `/GPU:0`; XLA matmul compiled and ran on `/GPU:0` |
| Retained build tree | About 14 GiB; no original build-duration log survived |

The historical build helper is in the sibling repository at
`/home/chakwong/python/dsge_hmc/scripts/build_tf_blackwell.sh`. Its Git blob is
unchanged from commit `688b355a445696754f418ac124a632707bfe0d88` and has
SHA-256 `2bc1433c244d135199808edd421e88c18c0cd5e4fd75cc38a107dd36ae3098ba`.
The wheel was written on 2026-04-04, while this helper was committed on
2026-04-06 and the surviving `.tf_configure.bazelrc` was modified on
2026-04-22. They are strong reconstruction evidence, not a contemporaneous
build log. The installed wheel independently confirms CUDA 12.8.1,
`compute_120`, Clang 20, the source-built version, and the wheel hash. It reports
only cuDNN major version 9. The exact original command, cuDNN minor version,
wall time, and peak resources were not preserved.

## Preflight: do not debug TensorFlow before this passes

Run GPU checks in a trusted/unsandboxed context. A sandboxed CUDA failure proves
only that the sandbox cannot reach the device.

For WSL2, install/update the NVIDIA driver on **Windows**. Do not install a
second Linux display driver inside WSL. `nvidia-smi` inside WSL must show the
RTX 5080 and compute capability 12.0:

```bash
nvidia-smi --query-gpu=name,driver_version,compute_cap,memory.total \
  --format=csv,noheader
```

Also record the platform before choosing the transfer route:

```bash
uname -a
sed -n '1,12p' /etc/os-release
uname -m
```

The existing wheel requires Linux x86-64 and CPython 3.11. A different Python
minor version cannot load it. Native Linux may work, but the closest reproduced
platform is WSL2 Ubuntu 22.04.

## Route A (recommended): transfer the proven wheel

### A1. Transfer and authenticate

Copy the wheel from the working machine:

```text
/home/chakwong/tf_blackwell_build/
  tensorflow-2.20.0.dev0+selfbuilt-cp311-cp311-linux_x86_64.whl
```

On the RTX 5080 machine, verify it before installation:

```bash
sha256sum tensorflow-2.20.0.dev0+selfbuilt-cp311-cp311-linux_x86_64.whl
```

Expected:

```text
d8c1b5a8bc50a53bd9a7d9a36bea68dd4ad03cc0c3543168155e3c9e4fdf6ee1
```

### A2. Create a clean environment

Do not install over the agent's failed build environment. Preserve that
environment for forensic comparison and create a new one:

```bash
conda create -n tfgpu-blackwell python=3.11 -y
conda activate tfgpu-blackwell
python -m pip install --upgrade pip setuptools wheel
```

Use pip, not conda, for TensorFlow and the NVIDIA CUDA user-space libraries.
The only system-level NVIDIA component needed at runtime should be the driver.

### A3. Install the known-working runtime set

The source environment currently runs successfully with these NVIDIA pip
libraries. Install them explicitly so that success does not depend on whatever
CUDA packages happen to be present globally:

```bash
python -m pip install \
  nvidia-cublas-cu12==12.9.2.10 \
  nvidia-cuda-cupti-cu12==12.9.79 \
  nvidia-cuda-nvcc-cu12==12.9.86 \
  nvidia-cuda-nvrtc-cu12==12.9.86 \
  nvidia-cuda-runtime-cu12==12.9.79 \
  nvidia-cudnn-cu12==9.20.0.48 \
  nvidia-cufft-cu12==11.4.1.4 \
  nvidia-curand-cu12==10.3.10.19 \
  nvidia-cusolver-cu12==11.7.5.82 \
  nvidia-cusparse-cu12==12.5.10.65 \
  nvidia-nccl-cu12==2.29.7 \
  nvidia-nvjitlink-cu12==12.9.86

python -m pip install --no-deps \
  ./tensorflow-2.20.0.dev0+selfbuilt-cp311-cp311-linux_x86_64.whl
```

These runtime versions are an observed working set, not the versions used to
compile the wheel. TensorFlow's build report remains CUDA 12.8.1. This
separation is normal: a sufficiently new NVIDIA driver and compatible newer
CUDA 12 user-space libraries can run code built against CUDA 12.8.1.

The custom wheel has deliberately broad dependencies on nightly Keras and
TensorBoard packages. Letting a future pip resolver choose those packages is
not reproducible. Create `/tmp/tensorflow-blackwell-core-constraints.txt` from
the core versions observed on the working machine:

```text
absl-py==2.4.0
astunparse==1.6.3
flatbuffers==25.12.19
gast==0.7.0
google-pasta==0.2.0
grpcio==1.80.0
h5py==3.14.0
keras-nightly==3.14.0.dev2026040404
libclang==18.1.1
ml-dtypes==0.5.4
numpy==2.1.3
opt-einsum==3.4.0
packaging==25.0
protobuf==5.29.6
requests==2.33.1
setuptools==80.10.2
six==1.17.0
tb-nightly==2.19.0a20250218
termcolor==3.3.0
typing-extensions==4.15.0
wrapt==2.1.2
```

Install that layer and check it before running TensorFlow:

```bash
python -m pip install -r /tmp/tensorflow-blackwell-core-constraints.txt
python -m pip check
```

At this base stage, `pip check` should pass. If a pinned nightly package has
disappeared from the package index, record that exact retrieval failure. Do not
silently choose the latest nightly and call it a reproduction.

Do not add `/usr/local/cuda/lib64` to `LD_LIBRARY_PATH` by default. It can cause
an unrelated system CUDA installation to shadow the environment's pinned pip
libraries. Add a library path only in response to a specific missing-library
diagnostic and record it.

### A4. Validate TensorFlow before adding TFP or the project

Save the following as `/tmp/tf_blackwell_canary.py`:

```python
import json

import tensorflow as tf

gpus = tf.config.list_physical_devices("GPU")
if len(gpus) != 1:
    raise SystemExit(f"expected exactly one GPU, found {gpus}")

details = tf.config.experimental.get_device_details(gpus[0])
build_info = tf.sysconfig.get_build_info()
print(json.dumps({
    "tensorflow": tf.__version__,
    "built_with_cuda": tf.test.is_built_with_cuda(),
    "build_info": build_info,
    "gpu": details,
}, indent=2, default=str))

if tuple(details.get("compute_capability", ())) != (12, 0):
    raise SystemExit(f"expected compute capability 12.0, found {details}")
if "compute_120" not in build_info.get("cuda_compute_capabilities", []):
    raise SystemExit("TensorFlow build does not explicitly contain compute_120")

with tf.device("/GPU:0"):
    a = tf.random.stateless_normal([512, 512], seed=[1, 2])
    b = tf.random.stateless_normal([512, 512], seed=[3, 4])
    eager = tf.matmul(a, b)
print("eager_device:", eager.device)
print("eager_sum:", float(tf.reduce_sum(eager)))

@tf.function(
    input_signature=[tf.TensorSpec([None, 128], tf.float32)],
    jit_compile=True,
)
def xla_gram(x):
    return tf.linalg.matmul(x, x, transpose_a=True)

x = tf.random.stateless_normal([512, 128], seed=[5, 6])
xla = xla_gram(x)
print("xla_device:", xla.device)
print("xla_shape:", xla.shape)
print("xla_sum:", float(tf.reduce_sum(xla)))

if "GPU:0" not in eager.device or "GPU:0" not in xla.device:
    raise SystemExit("canary did not execute both paths on GPU")
print("PASS: eager and XLA execution on Blackwell GPU")
```

Run it in a trusted GPU context:

```bash
python /tmp/tf_blackwell_canary.py 2>&1 | tee /tmp/tf_blackwell_canary.log
python -m pip freeze > /tmp/tfgpu-blackwell-pip-freeze.txt
```

The acceptance condition is not merely that TensorFlow lists a GPU. The run
must report all of the following:

- compute capability `(12, 0)`;
- `compute_120` in TensorFlow's build capabilities;
- eager output on `/GPU:0`;
- XLA output on `/GPU:0`;
- `Compiled cluster using XLA!` or equivalent successful compilation;
- a zero process exit status.

The source machine passed this exact class of test on 2026-08-06. It emitted
duplicate cuFFT/cuDNN/cuBLAS factory messages and `ptxas` register-spill
warnings, but completed successfully. Those messages are noisy diagnostics,
not failure evidence. A crash, non-finite result, wrong device, or failed XLA
compile is a failure.

### A5. Add project packages only after the base passes

Install project requirements in small layers and rerun the canary after each
layer. In particular, do not use the source machine's complete current freeze
as a clean specification. Its current probabilistic-programming layer is:

```text
tensorflow-probability==0.25.0
tf-keras==2.19.0
```

Those packages import and have been used here, but `pip check` reports that
`tf-keras 2.19.0` declares `tensorflow<2.20`. Treat this as known environment
debt, not as a recommended dependency solution. Resolve the other project's
TFP/Keras compatibility separately after the TensorFlow GPU/XLA base is
proven. Do not let pip silently replace the custom TensorFlow wheel.

## Route B: reproduce the source build

Use this only if Route A cannot work. Keep every phase separate and retain its
log; do not run an opaque `all` command.

### B1. Resource and tool preflight

The successful machine had 30 logical CPUs and 48 GiB RAM. The retained build
tree is 14 GiB, but peak disk and RAM were not recorded. Provision ample free
disk, RAM, and swap. If memory is tighter, reduce Bazel jobs instead of waiting
for an out-of-memory failure.

Install ordinary build tools:

```bash
sudo apt-get update
sudo apt-get install -y build-essential git curl wget unzip zip
```

Create the same Python environment:

```bash
conda create -n tfgpu-blackwell-build python=3.11 -y
conda activate tfgpu-blackwell-build
python -m pip install --upgrade pip setuptools wheel patchelf
```

The known build used the prebuilt LLVM 20.1.0 archive named
`LLVM-20.1.0-Linux-X64.tar.xz` and Bazelisk. Put them under a dedicated build
root, for example:

```text
$HOME/tf_blackwell_build/LLVM-20.1.0-Linux-X64/
$HOME/tf_blackwell_build/bin/bazel
```

The TensorFlow source declares Bazel 7.4.1 in `.bazelversion`; verify Bazelisk
selects it:

```bash
$HOME/tf_blackwell_build/bin/bazel --version
$HOME/tf_blackwell_build/LLVM-20.1.0-Linux-X64/bin/clang --version
```

### B2. Pin the exact source

Do not build whatever `nightly` points to today:

```bash
cd "$HOME/tf_blackwell_build"
git clone https://github.com/isbogdanov/tensorflow.git
cd tensorflow
git checkout ab2ab9d0b6f8fbbd686340670ee8572fb9ed8cb9
git rev-parse HEAD
```

The last command must print the pinned commit. If that commit is no longer
available from the fork, stop and record that source-retrieval blocker rather
than silently substituting current TensorFlow source.

### B3. Configure the hermetic CUDA build

The surviving `.tf_configure.bazelrc` was:

```bazelrc
build --action_env PYTHON_BIN_PATH="/home/chakwong/miniconda3/envs/tfgpu/bin/python"
build --action_env PYTHON_LIB_PATH="/home/chakwong/miniconda3/envs/tfgpu/lib/python3.11/site-packages"
build --python_path="/home/chakwong/miniconda3/envs/tfgpu/bin/python"
build --config=cuda_clang
build --action_env CLANG_CUDA_COMPILER_PATH="/home/chakwong/tf_blackwell_build/LLVM-20.1.0-Linux-X64/bin/clang"
build:cuda --repo_env HERMETIC_CUDA_VERSION="12.8.1"
build:cuda --repo_env HERMETIC_CUDNN_VERSION="9.8.0"
build:cuda --repo_env HERMETIC_CUDA_COMPUTE_CAPABILITIES="compute_120"
```

Generate the same settings with paths adjusted for the other user and
environment:

```bash
export BUILD_ROOT="$HOME/tf_blackwell_build"
export LLVM_HOME="$BUILD_ROOT/LLVM-20.1.0-Linux-X64"
export PATH="$LLVM_HOME/bin:$BUILD_ROOT/bin:$PATH"
export TF_NEED_CUDA=1
export CLANG_CUDA_COMPILER_PATH="$LLVM_HOME/bin/clang"
export HERMETIC_CUDA_VERSION=12.8.1
export HERMETIC_CUDNN_VERSION=9.8.0
export HERMETIC_CUDA_COMPUTE_CAPABILITIES=compute_120

cd "$BUILD_ROOT/tensorflow"
python configure.py
```

Review `.tf_configure.bazelrc`; do not assume that a successful configure step
selected the intended environment. It must name the active Python 3.11
executable, Clang 20, CUDA 12.8.1, cuDNN 9.8.0, and `compute_120`.

The build is hermetic: Bazel downloads the declared CUDA/cuDNN/NCCL build
inputs. A system CUDA toolkit is not the authority for this route. This is
preferable to mixing `/usr/local/cuda`, conda CUDA, and pip CUDA libraries.

### B4. Build the wheel

This is the command recorded by the historical helper, with a safer explicit
job variable:

```bash
cd "$BUILD_ROOT/tensorflow"
JOBS=$(( $(nproc) - 2 ))

"$BUILD_ROOT/bin/bazel" build \
  //tensorflow/tools/pip_package:wheel \
  --repo_env=WHEEL_NAME=tensorflow \
  --repo_env=HERMETIC_PYTHON_VERSION=3.11 \
  --config=cuda_clang \
  --config=cuda_wheel \
  --copt=-Wno-gnu-offsetof-extensions \
  --copt=-Wno-error \
  --copt=-Wno-c23-extensions \
  --copt=-Wno-macro-redefined \
  --copt=-Wno-unused-result \
  --host_copt=-Wno-unused-result \
  --verbose_failures \
  --jobs="$JOBS" \
  2>&1 | tee "$BUILD_ROOT/tensorflow-build.log"
```

If the shell has less memory than the working machine, start with a lower
`JOBS` value such as 8. A slower controlled build is better evidence than an
oversubscribed build killed by the kernel.

Locate, copy, and hash the result:

```bash
find bazel-bin/tensorflow/tools/pip_package/wheel_house -name '*.whl' -print
cp bazel-bin/tensorflow/tools/pip_package/wheel_house/*.whl "$BUILD_ROOT/"
sha256sum "$BUILD_ROOT"/*.whl
```

Do not expect a rebuilt wheel to have the historical SHA-256 unless the entire
toolchain and build are bit-reproducible. Record its source commit, Bazel
version, Clang version, Python version, hermetic CUDA/cuDNN settings, command,
hash, wall time, and peak resource observations.

### B5. Install into a separate runtime environment

Do not run research code from the build environment. Create a fresh CPython
3.11 runtime environment, install pinned NVIDIA pip libraries and the new
wheel as in Route A, and run the same eager-plus-XLA canary.

## Failure classification

Use the smallest failing layer; do not respond to every error by changing
TensorFlow source.

| Symptom | Classification and next check |
|---|---|
| `nvidia-smi` fails in trusted WSL | Windows driver/WSL device problem; TensorFlow is not yet under test |
| `nvidia-smi` passes but TensorFlow lists no GPU | Inspect `CUDA_VISIBLE_DEVICES`, wheel provenance, `tf.sysconfig.get_build_info()`, and CUDA library loading |
| GPU is listed but build capabilities omit `compute_120` | Wrong wheel for the stated target; do not promote it based on device listing |
| Eager matmul passes but XLA crashes or cannot compile | TensorFlow/XLA Blackwell support is still broken; capture the full log, build info, driver, and `ptxas` path |
| `ptxas` is missing | Verify `nvidia-cuda-nvcc-cu12` and its `nvidia/cuda_nvcc/bin/ptxas`; do not install a random full toolkit first |
| `libcuda.so` is missing in WSL | Driver bridge/WSL configuration issue, not a cuDNN or TensorFlow source issue |
| cuDNN/cuBLAS version or symbol error | Look for mixed system/conda/pip libraries and remove accidental `LD_LIBRARY_PATH` shadowing |
| Bazel process is killed | Resource failure; reduce `--jobs`, inspect RAM/swap/disk; it is not evidence against Blackwell support |
| TensorFlow imports but `pip check` fails after project packages | Dependency-layer incompatibility; return to the passing base env and add packages one layer at a time |

## Stop conditions and evidence to return

Stop changing the build when Route A passes. Source compilation is not a goal
in itself.

If both routes fail, return a bounded diagnostic packet containing:

```text
uname -a and /etc/os-release
nvidia-smi query output
Python executable and version
pip freeze and pip check
TensorFlow wheel filename and SHA-256
tf.__version__
tf.test.is_built_with_cuda()
tf.sysconfig.get_build_info()
physical GPU details and compute capability
complete eager/XLA canary log
source URL and exact commit, if rebuilt
.tf_configure.bazelrc
Bazel and Clang versions
exact Bazel command and first real compiler/linker failure
```

Do not conclude that the RTX 5080, CUDA installation, or TensorFlow source is
broken from a sandboxed probe, from `list_physical_devices` alone, or from a
Bazel out-of-memory kill. Conversely, do not call the setup successful until a
trusted XLA GPU canary and the project's smallest representative compiled
kernel both pass.

## References used for this reconstruction

- Local working wheel and its installed `direct_url.json` metadata.
- Local TensorFlow checkout and `.tf_configure.bazelrc`.
- `/home/chakwong/python/dsge_hmc/scripts/build_tf_blackwell.sh`.
- Conda history for `/home/chakwong/miniconda3/envs/tfgpu`.
- Trusted `nvidia-smi`, eager TensorFlow, and XLA probes run on 2026-08-06.
- TensorFlow 2.21.0 PyPI metadata and official `v2.21.0` `.bazelrc`, retrieved
  on 2026-08-06.
- TensorFlow installation guide: <https://www.tensorflow.org/install/pip>.
- Blackwell fork: <https://github.com/isbogdanov/tensorflow>.
