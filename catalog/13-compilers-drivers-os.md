# Compilers, drivers, firmware and operating systems for CPUs and GPUs

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## CPU compilers, linkers and C libraries

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | LLVM / Clang | Compiler infrastructure for CPUs, GPUs and accelerators; the usual starting point for a new target | Production | [llvm/llvm-project](https://github.com/llvm/llvm-project) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | GCC | GNU compiler collection (GitHub mirror) | Production | [gcc-mirror/gcc](https://github.com/gcc-mirror/gcc) | GPL-2.0 (strong copyleft) |
| Tool | RISC-V GNU toolchain | Builds GCC, binutils and newlib or glibc for RISC-V | Production | [riscv-collab/riscv-gnu-toolchain](https://github.com/riscv-collab/riscv-gnu-toolchain) | Mixed (GPL, LGPL, BSD) (mixed) |
| Tool | Binutils and GDB | Assembler, linker and debugger (GitHub mirror) | Production | [gnutools/binutils-gdb](https://github.com/gnutools/binutils-gdb) | GPL-2.0 (strong copyleft) |
| Tool | crosstool-NG | Builds cross-compilation toolchains | Production | [crosstool-ng/crosstool-ng](https://github.com/crosstool-ng/crosstool-ng) | GPL-2.0 (strong copyleft) |
| Tool | Picolibc | C library for small embedded systems | Production | [picolibc/picolibc](https://github.com/picolibc/picolibc) | BSD-3-Clause (permissive) |
| Tool | Rust compiler | Used for firmware such as Caliptra and Tock | Production | [rust-lang/rust](https://github.com/rust-lang/rust) | Apache-2.0 or MIT (permissive) |
| Tool | mold | Fast linker | Production | [rui314/mold](https://github.com/rui314/mold) | MIT (permissive) |

## GPU compilers and shader toolchains

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Mesa | Open user-space GPU stack: NIR compiler, RADV, NVK, ANV, Panfrost, Rusticl and more | Production | [gitlab.freedesktop.org/mesa/mesa](https://gitlab.freedesktop.org/mesa/mesa) | MIT (mostly) (permissive) |
| Tool | LLVM for AMD GPUs | AMD fork of LLVM with the AMDGPU backend and device libraries | Production | [ROCm/llvm-project](https://github.com/ROCm/llvm-project) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | HIPIFY | Translates CUDA source to HIP; now in amd/hipify of the AMD LLVM fork | Mature | [ROCm/llvm-project](https://github.com/ROCm/llvm-project) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | Intel Graphics Compiler | LLVM-based compiler for Intel GPUs | Production | [intel/intel-graphics-compiler](https://github.com/intel/intel-graphics-compiler) | MIT (permissive) |
| Tool | oneAPI DPC++ (SYCL) | SYCL compiler with Intel, NVIDIA and AMD backends | Production | [intel/llvm](https://github.com/intel/llvm) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | AdaptiveCpp | Independent SYCL implementation for CPUs and GPUs from several vendors | Mature | [AdaptiveCpp/AdaptiveCpp](https://github.com/AdaptiveCpp/AdaptiveCpp) | BSD-2-Clause (permissive) |
| Tool | PoCL | Portable OpenCL implementation, useful when bringing up new devices | Mature | [pocl/pocl](https://github.com/pocl/pocl) | MIT (permissive) |
| Tool | clspv | OpenCL C to Vulkan SPIR-V compiler | Mature | [google/clspv](https://github.com/google/clspv) | Apache-2.0 (permissive) |
| Tool | SPIRV-Tools | Assembler, optimizer and validator for SPIR-V | Production | [KhronosGroup/SPIRV-Tools](https://github.com/KhronosGroup/SPIRV-Tools) | Apache-2.0 (permissive) |
| Tool | SPIRV-LLVM Translator | Converts between LLVM IR and SPIR-V | Production | [KhronosGroup/SPIRV-LLVM-Translator](https://github.com/KhronosGroup/SPIRV-LLVM-Translator) | NCSA (University of Illinois) (permissive) |
| Tool | glslang | Khronos reference GLSL and HLSL front-end | Production | [KhronosGroup/glslang](https://github.com/KhronosGroup/glslang) | BSD-3-Clause and others (mixed) |
| Tool | Slang shading language | Shading language and compiler; unrelated to the SystemVerilog slang | Production | [shader-slang/slang](https://github.com/shader-slang/slang) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | DirectX Shader Compiler | HLSL to DXIL and SPIR-V compiler | Production | [microsoft/DirectXShaderCompiler](https://github.com/microsoft/DirectXShaderCompiler) | NCSA (University of Illinois) (permissive) |
| Tool | ZLUDA | Runs CUDA applications on non-NVIDIA GPUs | In development | [vosen/ZLUDA](https://github.com/vosen/ZLUDA) | Apache-2.0 (permissive) |

## AI and tensor compilers

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Apache TVM | ML compiler with custom hardware backends | Production | [apache/tvm](https://github.com/apache/tvm) | Apache-2.0 (permissive) |
| Tool | IREE | MLIR-based ML compiler and runtime | Production | [iree-org/iree](https://github.com/iree-org/iree) | Apache-2.0 (permissive) |
| Tool | Triton | Python language and compiler for GPU kernels | Production | [triton-lang/triton](https://github.com/triton-lang/triton) | MIT (permissive) |
| Tool | OpenXLA | Compiler behind JAX and TensorFlow for CPU, GPU and TPU | Production | [openxla/xla](https://github.com/openxla/xla) | Apache-2.0 (permissive) |
| Tool | StableHLO | Portable operator set between ML frameworks and compilers | Production | [openxla/stablehlo](https://github.com/openxla/stablehlo) | Apache-2.0 (permissive) |
| Tool | torch-mlir | PyTorch to MLIR bridge | Mature | [llvm/torch-mlir](https://github.com/llvm/torch-mlir) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | MLIR-AIE | MLIR toolchain for AMD AI Engine arrays | In development | [Xilinx/mlir-aie](https://github.com/Xilinx/mlir-aie) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | TT-MLIR | Tenstorrent MLIR compiler | In development | [tenstorrent/tt-mlir](https://github.com/tenstorrent/tt-mlir) | Apache-2.0 (permissive) |
| Tool | TT-Metalium | Tenstorrent low-level programming model and operator library | Production | [tenstorrent/tt-metal](https://github.com/tenstorrent/tt-metal) | Apache-2.0 (permissive) |
| Tool | tinygrad | Small ML framework with its own compiler and user-space GPU drivers | In development | [tinygrad/tinygrad](https://github.com/tinygrad/tinygrad) | MIT (permissive) |
| Tool | Halide | Language and compiler for image and array processing | Production | [halide/Halide](https://github.com/halide/Halide) | MIT (permissive) |

## GPU kernel drivers

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | nvdriver | Linux kernel driver for NVIDIA GPUs in Rust. Described as clean-room, but its agent rules call for decompiling the closed NVIDIA driver, so get legal advice before use | In development | [nvdriver/nvdriver](https://github.com/nvdriver/nvdriver) | MIT (permissive) |
| Tool | Linux DRM drivers | amdgpu, i915, xe, nouveau, nova, panfrost, panthor and msm, in drivers/gpu/drm | Production | [torvalds/linux](https://github.com/torvalds/linux) | GPL-2.0 (strong copyleft) |
| Tool | NVIDIA open GPU kernel modules | NVIDIA Linux kernel modules; needs closed GSP firmware and user-space libraries | Production | [NVIDIA/open-gpu-kernel-modules](https://github.com/NVIDIA/open-gpu-kernel-modules) | GPL-2.0 or MIT (permissive) |
| Tool | AMDGPU driver (ROCm DKMS source) | Out-of-tree version of the AMD kernel driver | Production | [ROCm/amdgpu](https://github.com/ROCm/amdgpu) | GPL-2.0 (strong copyleft) |
| Tool | Tenstorrent KMD | Small PCIe accelerator kernel driver, a readable reference | Production | [tenstorrent/tt-kmd](https://github.com/tenstorrent/tt-kmd) | GPL-2.0 (strong copyleft) |
| Tool | libdrm | User-space interface to the kernel DRM drivers | Production | [gitlab.freedesktop.org/mesa/drm](https://gitlab.freedesktop.org/mesa/drm) | MIT (permissive) |

## GPU runtimes and user-space drivers

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | ROCm (TheRock) | Build system and new home of the AMD open GPU compute platform | Production | [ROCm/TheRock](https://github.com/ROCm/TheRock) | MIT (permissive) |
| Tool | ROCm systems (ROCr, HIP, CLR, RCCL) | AMD runtime, HIP, collectives and system-level components | Production | [ROCm/rocm-systems](https://github.com/ROCm/rocm-systems) | MIT (per component) (permissive) |
| Tool | AMDVLK | AMD open Vulkan driver, superseded by RADV | Production | [GPUOpen-Drivers/AMDVLK](https://github.com/GPUOpen-Drivers/AMDVLK) | MIT (permissive) |
| Tool | Intel compute runtime | Level Zero and OpenCL driver for Intel GPUs | Production | [intel/compute-runtime](https://github.com/intel/compute-runtime) | MIT (permissive) |
| Tool | Level Zero | Low-level accelerator API loader and headers | Production | [oneapi-src/level-zero](https://github.com/oneapi-src/level-zero) | MIT (permissive) |
| Tool | NVIDIA GPU operator | Installs and manages NVIDIA drivers on Kubernetes | Production | [NVIDIA/gpu-operator](https://github.com/NVIDIA/gpu-operator) | Apache-2.0 (permissive) |
| Tool | Vulkan loader | Finds and dispatches to Vulkan drivers | Production | [KhronosGroup/Vulkan-Loader](https://github.com/KhronosGroup/Vulkan-Loader) | Apache-2.0 (permissive) |
| Tool | Vulkan CTS | Conformance tests for Vulkan and OpenGL drivers | Production | [KhronosGroup/VK-GL-CTS](https://github.com/KhronosGroup/VK-GL-CTS) | Apache-2.0 (permissive) |
| Tool | OpenCL CTS | Conformance tests for OpenCL drivers | Production | [KhronosGroup/OpenCL-CTS](https://github.com/KhronosGroup/OpenCL-CTS) | Apache-2.0 (permissive) |
| Tool | envytools | Reverse-engineered NVIDIA GPU documentation and tools | Research (last push 2023-10) | [envytools/envytools](https://github.com/envytools/envytools) | MIT (permissive) |

## Fabric, DMA and device drivers

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | rdma-core | User-space RDMA libraries and drivers | Production | [linux-rdma/rdma-core](https://github.com/linux-rdma/rdma-core) | GPL-2.0 or BSD (permissive) |
| Tool | UCX | Communication framework over RDMA, shared memory and GPU memory | Production | [openucx/ucx](https://github.com/openucx/ucx) | BSD-3-Clause (permissive) |
| Tool | libfabric | Fabric interface with provider plug-ins | Production | [ofiwg/libfabric](https://github.com/ofiwg/libfabric) | GPL-2.0 or BSD (permissive) |
| Tool | DPDK | User-space packet processing drivers | Production | [DPDK/dpdk](https://github.com/DPDK/dpdk) | BSD-3-Clause (libraries), GPL-2.0 (kernel parts) (mixed) |
| Tool | SPDK | User-space NVMe and storage drivers | Production | [spdk/spdk](https://github.com/spdk/spdk) | BSD-3-Clause (permissive) |
| Tool | AMD/Xilinx DMA drivers | QDMA and XDMA PCIe drivers for FPGA cards | Mature | [Xilinx/dma_ip_drivers](https://github.com/Xilinx/dma_ip_drivers) | BSD-3-Clause (driver code) and GPL-2.0 (mixed) |
| Tool | libcxl and ndctl | User-space tools for CXL and persistent memory devices | Production | [pmem/ndctl](https://github.com/pmem/ndctl) | GPL-2.0 (strong copyleft) |
| Tool | NCCL | NVIDIA collective communication library | Production | [NVIDIA/nccl](https://github.com/NVIDIA/nccl) | Apache-2.0 (permissive) |

## Boot and platform firmware

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | OpenSBI | RISC-V supervisor firmware, needed to boot Linux on most RISC-V cores | Production | [riscv-software-src/opensbi](https://github.com/riscv-software-src/opensbi) | BSD-2-Clause or Apache-2.0 (permissive) |
| Tool | RustSBI | RISC-V SBI implementation in Rust | Mature | [rustsbi/rustsbi](https://github.com/rustsbi/rustsbi) | MIT (permissive) |
| Tool | Trusted Firmware-A | Secure boot and runtime firmware for Arm (GitHub mirror) | Production | [ARM-software/arm-trusted-firmware](https://github.com/ARM-software/arm-trusted-firmware) | BSD-3-Clause (permissive) |
| Tool | OP-TEE | Trusted execution environment for Arm | Production | [OP-TEE/optee_os](https://github.com/OP-TEE/optee_os) | BSD-2-Clause (permissive) |
| Tool | U-Boot | Boot loader for most embedded and many server platforms | Production | [u-boot/u-boot](https://github.com/u-boot/u-boot) | GPL-2.0-or-later (strong copyleft) |
| Tool | EDK II | UEFI firmware reference implementation | Production | [tianocore/edk2](https://github.com/tianocore/edk2) | BSD-2-Clause-Patent (permissive) |
| Tool | coreboot | Open firmware for x86, Arm and RISC-V | Production | [coreboot/coreboot](https://github.com/coreboot/coreboot) | GPL-2.0 (strong copyleft) |
| Tool | openSIL | AMD open silicon initialization library for EPYC and Ryzen | In development | [openSIL/openSIL](https://github.com/openSIL/openSIL) | MIT (permissive) |
| Tool | ACPICA | ACPI reference implementation and tables compiler | Production | [open-acpica/acpica](https://github.com/open-acpica/acpica) | BSD-3-Clause (permissive) |

## Operating systems and embedded Linux builders

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Linux kernel | Main kernel for CPUs, SoCs and accelerators | Production | [torvalds/linux](https://github.com/torvalds/linux) | GPL-2.0 (strong copyleft) |
| Tool | FreeBSD | BSD operating system with RISC-V and Arm support | Production | [freebsd/freebsd-src](https://github.com/freebsd/freebsd-src) | BSD-2-Clause (permissive) |
| Tool | seL4 | Formally verified microkernel | Production | [seL4/seL4](https://github.com/seL4/seL4) | GPL-2.0 (kernel), BSD-2-Clause (user code) (mixed) |
| Tool | Zephyr | RTOS with RISC-V and custom SoC support | Production | [zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr) | Apache-2.0 (permissive) |
| Tool | FreeRTOS | Small real-time kernel | Production | [FreeRTOS/FreeRTOS-Kernel](https://github.com/FreeRTOS/FreeRTOS-Kernel) | MIT (permissive) |
| Tool | Tock | Secure embedded OS in Rust | Production | [tock/tock](https://github.com/tock/tock) | Apache-2.0 or MIT (permissive) |
| Tool | CHERIoT RTOS | RTOS for CHERIoT memory-safe cores | In development | [CHERIoT-Platform/cheriot-rtos](https://github.com/CHERIoT-Platform/cheriot-rtos) | MIT (permissive) |
| Tool | xv6 for RISC-V | Teaching OS, often the first OS run on a new core | Educational | [mit-pdos/xv6-riscv](https://github.com/mit-pdos/xv6-riscv) | MIT (permissive) |
| Tool | Buildroot | Builds small embedded Linux images (GitHub mirror) | Production | [buildroot/buildroot](https://github.com/buildroot/buildroot) | GPL-2.0-or-later (strong copyleft) |
| Tool | Yocto / OpenEmbedded core | Builds custom Linux distributions | Production | [openembedded/openembedded-core](https://github.com/openembedded/openembedded-core) | MIT and GPL-2.0 (mixed) |
| Tool | Xen | Type 1 hypervisor (GitHub mirror) | Production | [xen-project/xen](https://github.com/xen-project/xen) | GPL-2.0 (strong copyleft) |

## Performance and debug tools

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Linux perf | Profiler built on hardware performance counters, in tools/perf | Production | [torvalds/linux](https://github.com/torvalds/linux) | GPL-2.0 (strong copyleft) |
| Tool | LIKWID | Performance counter and topology tools for CPUs and GPUs | Mature | [RRZE-HPC/likwid](https://github.com/RRZE-HPC/likwid) | GPL-3.0 (strong copyleft) |
| Tool | NVBench | GPU kernel microbenchmark library | Mature | [NVIDIA/nvbench](https://github.com/NVIDIA/nvbench) | Apache-2.0 (permissive) |
| Tool | RenderDoc | Graphics frame debugger | Production | [baldurk/renderdoc](https://github.com/baldurk/renderdoc) | MIT (permissive) |
| Tool | Radeon GPU Profiler support (RGA) | Offline compiler and ISA analyzer for AMD GPUs | Production | [GPUOpen-Tools/radeon_gpu_analyzer](https://github.com/GPUOpen-Tools/radeon_gpu_analyzer) | MIT (permissive) |
