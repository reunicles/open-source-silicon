# Specification, architecture and system modeling

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## ISA specifications and golden models

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Spec | RISC-V ISA Manual | The RISC-V unprivileged and privileged architecture specifications | Production | [riscv/riscv-isa-manual](https://github.com/riscv/riscv-isa-manual) | CC-BY-4.0 (permissive) |
| Spec | RISC-V Unified Database | Machine-readable database of RISC-V instructions, CSRs and extensions that generates docs and tools | In development | [riscv/riscv-unified-db](https://github.com/riscv/riscv-unified-db) | BSD-3-Clause-Clear (permissive) |
| Spec | RISC-V Opcodes | Machine-readable instruction encodings used to generate decoders and headers | Mature | [riscv/riscv-opcodes](https://github.com/riscv/riscv-opcodes) | BSD-3-Clause (permissive) |
| Spec | RISC-V Debug Spec | External debug and trace-trigger specification | Production | [riscv/riscv-debug-spec](https://github.com/riscv/riscv-debug-spec) | CC-BY-4.0 (permissive) |
| Tool | Sail RISC-V | The official formal, executable golden model of the RISC-V ISA | Mature | [riscv/sail-riscv](https://github.com/riscv/sail-riscv) | BSD-2-Clause (permissive) |
| Tool | Sail | Language for writing precise ISA semantics, with C, SystemVerilog and theorem-prover backends | Mature | [rems-project/sail](https://github.com/rems-project/sail) | BSD-2-Clause (permissive) |
| Tool | Spike | Reference RISC-V ISA simulator, commonly used as a co-simulation golden model | Production | [riscv-software-src/riscv-isa-sim](https://github.com/riscv-software-src/riscv-isa-sim) | BSD-3-Clause (permissive) |
| Spec | OCP Open Chiplet Economy (Bunch of Wires) | Open Compute Project chiplet work, including the Bunch of Wires die-to-die PHY specification | In development | [opencompute.org/projects/server/open-chiplet-economy](https://www.opencompute.org/projects/server/open-chiplet-economy/) | Specification (OCP terms) |

## Register, memory map and spec-to-RTL tools

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | SystemRDL Compiler | SystemRDL 2.0 front-end that other register generators build on | Mature | [SystemRDL/systemrdl-compiler](https://github.com/SystemRDL/systemrdl-compiler) | MIT (permissive) |
| Tool | PeakRDL | Command-line toolchain: SystemRDL to RTL, C headers, HTML docs, UVM and IP-XACT | Mature | [SystemRDL/PeakRDL](https://github.com/SystemRDL/PeakRDL) | LGPL-3.0 (weak copyleft) |
| Tool | PeakRDL-regblock | Generates a SystemVerilog CSR block from SystemRDL | Mature | [SystemRDL/PeakRDL-regblock](https://github.com/SystemRDL/PeakRDL-regblock) | LGPL-3.0 (weak copyleft) |
| Tool | PeakRDL-uvm | Generates a UVM register model from SystemRDL | Mature | [SystemRDL/PeakRDL-uvm](https://github.com/SystemRDL/PeakRDL-uvm) | LGPL-3.0 (weak copyleft) |
| Tool | RgGen | CSR generator from YAML, TOML, Ruby or spreadsheets to RTL, UVM RAL, C and docs | Mature | [rggen/rggen](https://github.com/rggen/rggen) | MIT (permissive) |
| Tool | hdl-registers | Fast register code generator for VHDL and SystemVerilog, with C and C++ headers | Mature | [hdl-registers/hdl-registers](https://github.com/hdl-registers/hdl-registers) | BSD-3-Clause (permissive) |
| Tool | ORDT | Register RTL, model and doc generator from SystemRDL or JSpec | Mature | [Juniper/open-register-design-tool](https://github.com/Juniper/open-register-design-tool) | Apache-2.0 (permissive) |
| Tool | OpenTitan regtool / reggen | Hjson register descriptions to RTL, DV and headers; lives in util/reggen of OpenTitan | Production | [lowRISC/opentitan](https://github.com/lowRISC/opentitan) | Apache-2.0 (permissive) |
| Tool | Kactus2 | Graphical IP-XACT (IEEE 1685) editor for IP packaging and SoC integration | Mature | [kactus2/kactus2dev](https://github.com/kactus2/kactus2dev) | GPL-2.0 (strong copyleft) |
| Tool | Corsair | Register map generator from JSON or YAML | In development (archived) | [esynr3z/corsair](https://github.com/esynr3z/corsair) | MIT (permissive) |

## Diagrams and documentation

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | WaveDrom | Timing diagrams from JSON for specs and datasheets | Mature | [wavedrom/wavedrom](https://github.com/wavedrom/wavedrom) | MIT (permissive) |
| Tool | bitfield | Register bit-field diagrams from JSON | Mature | [wavedrom/bitfield](https://github.com/wavedrom/bitfield) | MIT (permissive) |
| Tool | TerosHDL | VS Code HDL IDE with documentation, state-machine viewer and tool integration | Mature | [TerosTechnology/vscode-terosHDL](https://github.com/TerosTechnology/vscode-terosHDL) | GPL-3.0 (strong copyleft) |
| Tool | Symbolator | Component symbols from HDL source | Mature (last push 2023-02) | [kevinpt/symbolator](https://github.com/kevinpt/symbolator) | MIT (permissive) |
| Tool | netlistsvg | Draws schematics as SVG from Yosys JSON netlists | Mature (last push 2024-01) | [nturley/netlistsvg](https://github.com/nturley/netlistsvg) | MIT (permissive) |

## Architecture and performance simulators

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | htsim (UEC) | Packet-level simulator from the Ultra Ethernet Consortium | In development | [ultraethernet/uet-htsim](https://github.com/ultraethernet/uet-htsim) | BSD-2-Clause (permissive) |
| Tool | gem5 | The standard full-system computer architecture simulator | Production | [gem5/gem5](https://github.com/gem5/gem5) | BSD-3-Clause (permissive) |
| Tool | ChampSim | Trace-based simulator for caches, prefetchers and branch predictors | Mature | [ChampSim/ChampSim](https://github.com/ChampSim/ChampSim) | Apache-2.0 (permissive) |
| Tool | Sniper | Fast parallel x86 and RISC-V multicore simulator | Mature | [snipersim/snipersim](https://github.com/snipersim/snipersim) | MIT (permissive) |
| Tool | SST | Parallel discrete-event framework for HPC system simulation | Mature | [sstsimulator/sst-core](https://github.com/sstsimulator/sst-core) | BSD-3-Clause (permissive) |
| Tool | Sparta | C++ framework for cycle-accurate performance models, used by the Olympia RISC-V model | Mature | [sparcians/map](https://github.com/sparcians/map) | Apache-2.0 (permissive) |
| Tool | Olympia | Example out-of-order RISC-V performance model built on Sparta | In development | [riscv-software-src/riscv-perf-model](https://github.com/riscv-software-src/riscv-perf-model) | Apache-2.0 (permissive) |
| Tool | GPGPU-Sim | Cycle-level GPU simulator running CUDA and OpenCL | Mature | [gpgpu-sim/gpgpu-sim_distribution](https://github.com/gpgpu-sim/gpgpu-sim_distribution) | BSD-3-Clause (permissive) |
| Tool | Accel-Sim | Trace-driven GPU simulation framework validated against NVIDIA hardware | Mature | [accel-sim/accel-sim-framework](https://github.com/accel-sim/accel-sim-framework) | BSD-2-Clause (permissive) |
| Tool | Vortex | RISC-V GPGPU with matching RTL and cycle-level simulator | FPGA-proven | [vortexgpgpu/vortex](https://github.com/vortexgpgpu/vortex) | Apache-2.0 (permissive) |
| Tool | MGPUSim | Multi-GPU simulator built on the Akita engine | Research | [sarchlab/mgpusim](https://github.com/sarchlab/mgpusim) | MIT (permissive) |
| Tool | Ramulator 2 | Cycle-accurate DRAM simulator covering DDR5, LPDDR5, GDDR6 and HBM3 | Mature | [CMU-SAFARI/ramulator2](https://github.com/CMU-SAFARI/ramulator2) | MIT (permissive) |
| Tool | DRAMSys | SystemC TLM-2.0 DRAM subsystem design-space exploration | Mature | [tukl-msd/DRAMSys](https://github.com/tukl-msd/DRAMSys) | BSD-3-Clause (permissive) |
| Tool | ASTRA-sim | Distributed AI training and scale-up/scale-out fabric simulator | In development | [astra-sim/astra-sim](https://github.com/astra-sim/astra-sim) | MIT (permissive) |
| Tool | ns-3 | Discrete-event network simulator for fabrics and protocols | Production | [nsnam/ns-3-dev-git](https://github.com/nsnam/ns-3-dev-git) | GPL-2.0 (strong copyleft) |
| Tool | DRAMsim3 | Cycle-accurate DRAM simulator with thermal model | Mature (last push 2024-08) | [umd-memsys/DRAMsim3](https://github.com/umd-memsys/DRAMsim3) | MIT (permissive) |
| Tool | BookSim 2 | Cycle-accurate interconnection network simulator | Mature (last push 2024-06) | [booksim/booksim2](https://github.com/booksim/booksim2) | BSD-3-Clause (permissive) |

## AI accelerator modeling

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Timeloop | Loop-nest mapping, performance and energy model for DNN accelerators | Mature | [NVlabs/timeloop](https://github.com/NVlabs/timeloop) | BSD-3-Clause (permissive) |
| Tool | Accelergy | Architecture-level energy and area estimation, pairs with Timeloop | Mature | [Accelergy-Project/accelergy](https://github.com/Accelergy-Project/accelergy) | MIT (permissive) |
| Tool | SCALE-Sim | Cycle-accurate systolic array simulator | Mature | [scalesim-project/SCALE-Sim](https://github.com/scalesim-project/SCALE-Sim) | MIT (permissive) |
| Tool | ZigZag | Accelerator architecture and mapping design-space exploration | In development | [KULeuven-MICAS/zigzag](https://github.com/KULeuven-MICAS/zigzag) | MIT (permissive) |
| Tool | Stream | Multi-core accelerator scheduling exploration on top of ZigZag | Research | [KULeuven-MICAS/stream](https://github.com/KULeuven-MICAS/stream) | MIT (permissive) |
| Tool | ONNXim | Fast cycle-level multi-core NPU simulator that takes ONNX models | Research | [PSAL-POSTECH/ONNXim](https://github.com/PSAL-POSTECH/ONNXim) | MIT (permissive) |
| Tool | MAESTRO | Analytical dataflow cost model | Research (last push 2024-04) | [maestro-project/maestro](https://github.com/maestro-project/maestro) | MIT (permissive) |
| Tool | NeuroSim | Circuit-to-system model for compute-in-memory accelerators | Research (last push 2024-02) | [neurosim/DNN_NeuroSim_V2.1](https://github.com/neurosim/DNN_NeuroSim_V2.1) | CC-BY-NC-4.0 (non-commercial) |
| Tool | McPAT | Power, area and timing model for multicore processors | Mature (last push 2020-08) | [HewlettPackard/mcpat](https://github.com/HewlettPackard/mcpat) | BSD-3-Clause (permissive) |
| Tool | CACTI | Cache, SRAM and DRAM access time, power and area model; still the usual reference | Mature (last push 2024-06) | [HewlettPackard/cacti](https://github.com/HewlettPackard/cacti) | Custom permissive (HP) (permissive) |

## Virtual platforms and SystemC

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | QEMU | Fast functional emulator used for pre-silicon software bring-up | Production | [qemu/qemu](https://github.com/qemu/qemu) | GPL-2.0 (strong copyleft) |
| Tool | Renode | Deterministic multi-node embedded system emulator with Verilator co-simulation | Production | [renode/renode](https://github.com/renode/renode) | MIT (permissive) |
| Tool | SystemC | Accellera reference implementation of IEEE 1666 | Production | [accellera-official/systemc](https://github.com/accellera-official/systemc) | Apache-2.0 (permissive) |
| Tool | RISC-V VP++ | SystemC TLM RISC-V virtual prototype that boots Linux | In development | [ics-jku/riscv-vp-plusplus](https://github.com/ics-jku/riscv-vp-plusplus) | MIT (permissive) |
| Tool | GVSoC | PULP full-platform simulator with timing | In development | [gvsoc/gvsoc](https://github.com/gvsoc/gvsoc) | Apache-2.0 (permissive) |
| Tool | libsystemctlm-soc | SystemC TLM bridges to AXI, ACE, CHI, CXS and PCIe for QEMU and RTL co-simulation | Mature | [Xilinx/libsystemctlm-soc](https://github.com/Xilinx/libsystemctlm-soc) | MIT (permissive) |
