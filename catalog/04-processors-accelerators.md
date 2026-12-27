# Digital IP: CPUs, GPUs and AI accelerators

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Application-class RISC-V cores

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | mmRISC-2 | RV64GC core that boots Linux 7.2 on an Arty A7 FPGA at 50 MHz (AI-built: Claude Opus 5.5 and earlier) | FPGA-proven | [munetomo-maruyama/mmRISC-2](https://github.com/munetomo-maruyama/mmRISC-2) | Apache-2.0 (permissive) |
| IP | Slopcore | RV64GCV core and SoC that boots Debian on AWS F2 FPGAs | FPGA-proven | [bubblebabyboi/slopcore](https://github.com/bubblebabyboi/slopcore) | GPL-3.0 (strong copyleft) |
| IP | XiangShan | High-performance out-of-order RV64 core | Silicon-proven | [OpenXiangShan/XiangShan](https://github.com/OpenXiangShan/XiangShan) | MulanPSL-2.0 (permissive) |
| IP | CVA6 | 6-stage configurable Linux-capable core, formerly Ariane | Silicon-proven | [openhwfoundation/cva6](https://github.com/openhwfoundation/cva6) | SHL-0.51 (permissive) |
| IP | Rocket Chip | In-order RV64 core and SoC generator | Silicon-proven | [chipsalliance/rocket-chip](https://github.com/chipsalliance/rocket-chip) | BSD-3-Clause and Apache-2.0 (mixed) |
| IP | BOOM | Berkeley out-of-order RV64 core | Silicon-proven | [riscv-boom/riscv-boom](https://github.com/riscv-boom/riscv-boom) | BSD-3-Clause (permissive) |
| IP | OpenC910 | Alibaba T-Head 12-stage out-of-order core used in commercial SoCs | Production (last push 2024-06) | [XUANTIE-RV/openc910](https://github.com/XUANTIE-RV/openc910) | Apache-2.0 (permissive) |
| IP | OpenC906 | T-Head 5-stage in-order RV64 core used in commercial SoCs | Production (last push 2024-06) | [XUANTIE-RV/openc906](https://github.com/XUANTIE-RV/openc906) | Apache-2.0 (permissive) |
| IP | CORE-V Wally | Configurable RV32 and RV64 core with textbook and full verification | FPGA-proven | [openhwfoundation/cvw](https://github.com/openhwfoundation/cvw) | SHL-2.1 (permissive) |
| IP | NaxRiscv | Out-of-order Linux-capable core tuned for FPGA | FPGA-proven | [SpinalHDL/NaxRiscv](https://github.com/SpinalHDL/NaxRiscv) | MIT (permissive) |
| IP | VexiiRiscv | Dual-issue in-order successor to VexRiscv | FPGA-proven | [SpinalHDL/VexiiRiscv](https://github.com/SpinalHDL/VexiiRiscv) | MIT (permissive) |
| IP | BlackParrot | Linux-capable cache-coherent RV64 multicore | Silicon-proven | [black-parrot/black-parrot](https://github.com/black-parrot/black-parrot) | BSD-3-Clause (permissive) |

## Embedded RISC-V cores

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | auto-arch-tournament | AI-agent research loop that evolves an RV32IM core with formal checks (AI-built: several models) | Research | [FeSens/auto-arch-tournament](https://github.com/FeSens/auto-arch-tournament) | Apache-2.0 (permissive) |
| IP | Ibex | 32-bit 2-stage core used in OpenTitan | Production | [lowRISC/ibex](https://github.com/lowRISC/ibex) | Apache-2.0 (permissive) |
| IP | CV32E40P | 4-stage RV32IMFC core with DSP extensions, formerly RI5CY | Silicon-proven | [openhwfoundation/cv32e40p](https://github.com/openhwfoundation/cv32e40p) | SHL-0.51 (permissive) |
| IP | VeeR EL2 | Western Digital-origin RV32 core used in Caliptra | Production | [chipsalliance/Cores-VeeR-EL2](https://github.com/chipsalliance/Cores-VeeR-EL2) | Apache-2.0 (permissive) |
| IP | VeeR EH1 | Dual-issue 9-stage RV32 core | Production | [chipsalliance/Cores-VeeR-EH1](https://github.com/chipsalliance/Cores-VeeR-EH1) | Apache-2.0 (permissive) |
| IP | PicoRV32 | Size-optimized RV32 core | Silicon-proven (archived) | [YosysHQ/picorv32](https://github.com/YosysHQ/picorv32) | ISC (permissive) |
| IP | SERV | Bit-serial RISC-V core, the smallest available | Silicon-proven | [olofk/serv](https://github.com/olofk/serv) | ISC (permissive) |
| IP | VexRiscv | Configurable FPGA-friendly RV32 core | Silicon-proven | [SpinalHDL/VexRiscv](https://github.com/SpinalHDL/VexRiscv) | MIT (permissive) |
| IP | NEORV32 | VHDL RV32 microcontroller SoC with excellent documentation | FPGA-proven | [stnolting/neorv32](https://github.com/stnolting/neorv32) | BSD-3-Clause (permissive) |
| IP | Hazard3 | RV32 core shipped in the Raspberry Pi RP2350 | Production | [Wren6991/Hazard3](https://github.com/Wren6991/Hazard3) | Apache-2.0 (permissive) |
| IP | SCR1 | Syntacore microcontroller-class RV32 core | Silicon-proven | [syntacore/scr1](https://github.com/syntacore/scr1) | SHL-2.0 (permissive) |
| IP | DarkRISCV | Small RV32 core | FPGA-proven | [darklife/darkriscv](https://github.com/darklife/darkriscv) | BSD-3-Clause (permissive) |
| IP | KianV | Linux and XV6 capable small RISC-V SoC, taped out through open shuttles | Silicon-proven | [splinedrive/kianRiscV](https://github.com/splinedrive/kianRiscV) | ISC (permissive) |
| IP | CV32E40X | Compute-oriented 4-stage core with a custom extension interface | Mature (last push 2024-11) | [openhwfoundation/cv32e40x](https://github.com/openhwfoundation/cv32e40x) | SHL-0.51 (permissive) |

## Other CPUs

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | Microwatt | Small OpenPOWER core in VHDL | FPGA-proven | [antonblanchard/microwatt](https://github.com/antonblanchard/microwatt) | CC-BY-4.0 (with IBM patent terms) (permissive) |
| IP | mor1kx | OpenRISC 1000 core | Mature | [openrisc/mor1kx](https://github.com/openrisc/mor1kx) | CERN-OHL-W-2.0 (weak copyleft) |
| IP | ZipCPU | Small RISC core, with formal proofs | FPGA-proven | [ZipCPU/zipcpu](https://github.com/ZipCPU/zipcpu) | GPL-3.0 (strong copyleft) |
| IP | OpenSPARC T1 (via OpenPiton) | Modified OpenSPARC T1 manycore | Silicon-proven | [PrincetonUniversity/openpiton](https://github.com/PrincetonUniversity/openpiton) | GPL-2.0 (OpenSPARC parts), BSD-3-Clause (Princeton parts) (mixed) |
| IP | A2O | IBM out-of-order POWER core | FPGA-proven (archived) | [openpower-cores/a2o](https://github.com/openpower-cores/a2o) | Apache-2.0 (with IBM patent terms) (permissive) |

## Vector, DSP and manycore

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | Ara | RISC-V vector 1.0 unit for CVA6 | Silicon-proven | [pulp-platform/ara](https://github.com/pulp-platform/ara) | SHL-0.51 (permissive) |
| IP | Saturn | Compact RVV 1.0 unit generator for Rocket and Shuttle | In development | [ucb-bar/saturn-vectors](https://github.com/ucb-bar/saturn-vectors) | BSD-3-Clause (permissive) |
| IP | Snitch cluster | Tiny cores with streaming FPUs for high energy efficiency | Silicon-proven | [pulp-platform/snitch_cluster](https://github.com/pulp-platform/snitch_cluster) | Apache-2.0 (permissive) |
| IP | MemPool | 256 to 1024 cores sharing low-latency L1 | Research | [pulp-platform/mempool](https://github.com/pulp-platform/mempool) | Apache-2.0 (permissive) |
| IP | Occamy | Chiplet-based manycore system design from ETH Zurich | Silicon-proven | [pulp-platform/occamy](https://github.com/pulp-platform/occamy) | Apache-2.0 (permissive) |
| IP | HammerBlade manycore | Tile-based RISC-V manycore | Silicon-proven | [bespoke-silicon-group/bsg_manycore](https://github.com/bespoke-silicon-group/bsg_manycore) | SHL-0.51 (permissive) |

## GPUs

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | Vortex GPGPU | Full-stack RISC-V GPGPU with OpenCL and Vulkan work | FPGA-proven | [vortexgpgpu/vortex](https://github.com/vortexgpgpu/vortex) | Apache-2.0 (permissive) |
| IP | Nyuzi | Experimental GPGPU with LLVM toolchain | FPGA-proven | [jbush001/NyuziProcessor](https://github.com/jbush001/NyuziProcessor) | Apache-2.0 (permissive) |
| IP | MIAOW | GPU implementing a subset of AMD Southern Islands ISA | FPGA-proven | [VerticalResearchGroup/miaow](https://github.com/VerticalResearchGroup/miaow) | BSD-3-Clause (permissive) |
| IP | Ventus | RISC-V vector-based GPGPU from Tsinghua | FPGA-proven | [THU-DSP-LAB/ventus-gpgpu](https://github.com/THU-DSP-LAB/ventus-gpgpu) | MulanPSL-2.0 (permissive) |
| IP | tiny-gpu | Minimal GPU for learning | Educational (last push 2024-08) | [adam-maj/tiny-gpu](https://github.com/adam-maj/tiny-gpu) | None stated (ask the author) (no license) |

## AI accelerators and NPUs

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | Chip design by conversation | NPU array of 262,144 MACs taken from RTL to layout on ASAP7 with Yosys and OpenROAD; full DRC and LVS were not run (AI-built: Claude Opus 5.5) | Research | [AnonymousR2021/chip-design-by-conversation](https://github.com/AnonymousR2021/chip-design-by-conversation) | Apache-2.0 (permissive) |
| IP | openTPU | Accelerator with RTL, ISA, simulator and compiler that runs small LLMs on Kintex-7 (AI-built: model not named) | FPGA-proven | [FeSens/openTPU](https://github.com/FeSens/openTPU) | Apache-2.0 (permissive) |
| IP | APEX inference tile | Transformer decoder layer in RTL, shown running Qwen2.5-0.5B on an FPGA | FPGA-proven | [SigmanticAI/apex-inference-chip](https://github.com/SigmanticAI/apex-inference-chip) | Apache-2.0 (permissive) |
| IP | gateGPT | Small character-level transformer in Verilog on a Virtex-5 FPGA | FPGA-proven | [fguzman82/gateGPT](https://github.com/fguzman82/gateGPT) | None stated |
| IP | Coral NPU | Google RISC-V based low-power edge ML core | In development | [google-coral/coralnpu](https://github.com/google-coral/coralnpu) | Apache-2.0 (permissive) |
| IP | tiny-tpu | Small TPU for learning | Educational | [tiny-tpu-v2/tiny-tpu](https://github.com/tiny-tpu-v2/tiny-tpu) | None stated (ask the author) (no license) |
| IP | NVDLA | NVIDIA Deep Learning Accelerator; stable but no longer developed | Production (last push 2022-03) | [nvdla/hw](https://github.com/nvdla/hw) | NVIDIA Open NVDLA License (permissive) |
| IP | Gemmini | Systolic array generator integrated in Chipyard | Silicon-proven | [ucb-bar/gemmini](https://github.com/ucb-bar/gemmini) | BSD-3-Clause (permissive) |
| IP | RedMulE | FP16 and FP8 matrix engine for PULP clusters | Silicon-proven | [pulp-platform/redmule](https://github.com/pulp-platform/redmule) | SHL-0.51 (permissive) |
| IP | NE16 | Quantized convolution engine for PULP | Silicon-proven (last push 2022-10) | [pulp-platform/ne16](https://github.com/pulp-platform/ne16) | SHL-0.51 (permissive) |
| Tool | CFU Playground | Framework for custom ML instructions on small FPGA SoCs | FPGA-proven | [google/CFU-Playground](https://github.com/google/CFU-Playground) | Apache-2.0 (permissive) |
| Tool | cgra4ml | Workflow to build ML SoCs for FPGA and ASIC | Research | [KastnerRG/cgra4ml](https://github.com/KastnerRG/cgra4ml) | Apache-2.0 (permissive) |
| IP | VTA (Apache TVM) | Programmable accelerator with TVM compiler support | FPGA-proven (last push 2024-04) | [apache/tvm-vta](https://github.com/apache/tvm-vta) | Apache-2.0 (permissive) |
