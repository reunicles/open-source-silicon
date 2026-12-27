# Simulation, verification and formal

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## RTL simulators

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Verilator | Fastest open SystemVerilog simulator; compiles RTL to C++ and supports a growing part of UVM | Production | [verilator/verilator](https://github.com/verilator/verilator) | LGPL-3.0 or Artistic-2.0 (weak copyleft) |
| Tool | Icarus Verilog | Event-driven Verilog simulator with four-state logic | Production | [steveicarus/iverilog](https://github.com/steveicarus/iverilog) | GPL-2.0 (strong copyleft) |
| Tool | GHDL | VHDL simulator and synthesis front-end | Production | [ghdl/ghdl](https://github.com/ghdl/ghdl) | GPL-2.0 (strong copyleft) |
| Tool | NVC | VHDL compiler and simulator with strong VHDL-2008 and 2019 support | Mature | [nickg/nvc](https://github.com/nickg/nvc) | GPL-3.0 (strong copyleft) |
| Tool | CXXRTL (in Yosys) | Yosys backend that generates C++ simulation models | Mature | [YosysHQ/yosys](https://github.com/YosysHQ/yosys) | ISC (permissive) |
| Tool | Arcilator (in CIRCT) | Fast cycle-based simulator from CIRCT | In development | [llvm/circt](https://github.com/llvm/circt) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | GEM | GPU-accelerated RTL logic simulator from NVIDIA Research | Research | [NVlabs/GEM](https://github.com/NVlabs/GEM) | Apache-2.0 (permissive) |
| Tool | ESSENT | High-performance simulator exploiting low activity | Research | [ucsc-vama/essent](https://github.com/ucsc-vama/essent) | BSD-3-Clause (permissive) |

## Testbench frameworks and methodology

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | cocotb | Python coroutine-based verification framework | Production | [cocotb/cocotb](https://github.com/cocotb/cocotb) | BSD-3-Clause (permissive) |
| Tool | cocotb-bus | Bus drivers and monitors for cocotb | Mature | [cocotb/cocotb-bus](https://github.com/cocotb/cocotb-bus) | BSD-3-Clause (permissive) |
| Tool | pyuvm | UVM written in Python on top of cocotb | Mature | [pyuvm/pyuvm](https://github.com/pyuvm/pyuvm) | Apache-2.0 (permissive) |
| Tool | UVM reference library | Accellera UVM (IEEE 1800.2) SystemVerilog library | Production (last push 2024-09) | [accellera-official/uvm-core](https://github.com/accellera-official/uvm-core) | Apache-2.0 (permissive) |
| Tool | UVVM | VHDL verification methodology and VIP library | Production | [UVVM/UVVM](https://github.com/UVVM/UVVM) | Apache-2.0 (permissive) |
| Tool | OSVVM | VHDL verification methodology with coverage and randomization | Production | [OSVVM/OSVVM](https://github.com/OSVVM/OSVVM) | Apache-2.0 (permissive) |
| Tool | VUnit | Unit testing framework for VHDL and SystemVerilog | Production | [VUnit/vunit](https://github.com/VUnit/vunit) | MPL-2.0 (weak copyleft) |
| Tool | SVUnit | Unit testing framework for SystemVerilog | Mature | [svunit/svunit](https://github.com/svunit/svunit) | Apache-2.0 (permissive) |
| Tool | PyVSC | Constrained random stimulus and coverage in Python | Mature | [fvutils/pyvsc](https://github.com/fvutils/pyvsc) | Apache-2.0 (permissive) |
| Tool | PyUCIS | Python API and tools for UCIS coverage databases | In development | [fvutils/pyucis](https://github.com/fvutils/pyucis) | Apache-2.0 (permissive) |
| Tool | DVSim | Regression runner used by OpenTitan | In development | [lowRISC/dvsim](https://github.com/lowRISC/dvsim) | Apache-2.0 (permissive) |
| Tool | chiseltest | Older Chisel test library, replaced by ChiselSim | Mature (archived) | [ucb-bar/chiseltest](https://github.com/ucb-bar/chiseltest) | BSD-3-Clause (permissive) |

## Verification IP

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | TVIP-AXI | UVM VIP for AXI4 and AXI4-Lite | Mature | [taichi-ishitani/tvip-axi](https://github.com/taichi-ishitani/tvip-axi) | Apache-2.0 (permissive) |
| IP | cocotbext-axi | AXI, AXI-Lite and AXI-Stream models for cocotb | Mature | [alexforencich/cocotbext-axi](https://github.com/alexforencich/cocotbext-axi) | MIT (permissive) |
| IP | cocotbext-pcie | PCIe simulation models for cocotb, including vendor hard IP models | Mature | [alexforencich/cocotbext-pcie](https://github.com/alexforencich/cocotbext-pcie) | MIT (permissive) |
| IP | cocotbext-eth | Ethernet and PTP models for cocotb | Mature | [alexforencich/cocotbext-eth](https://github.com/alexforencich/cocotbext-eth) | MIT (permissive) |
| IP | OpenTitan DV library | UVM agents for TileLink, SPI, I2C, UART, JTAG and USB, in hw/dv | Production | [lowRISC/opentitan](https://github.com/lowRISC/opentitan) | Apache-2.0 (permissive) |
| IP | CORE-V-VERIF | UVM environments and agents for CORE-V RISC-V cores | Production | [openhwfoundation/core-v-verif](https://github.com/openhwfoundation/core-v-verif) | SHL-2.0 (permissive) |
| IP | Mirafra AXI4 AVIP | Accelerated VIP for AXI4 with separate HVL and HDL tops | In development | [mbits-mirafra/axi4_avip](https://github.com/mbits-mirafra/axi4_avip) | MIT (permissive) |

## RISC-V processor verification

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | RISCV-DV | UVM random instruction generator for RISC-V cores | Production | [chipsalliance/riscv-dv](https://github.com/chipsalliance/riscv-dv) | Apache-2.0 (permissive) |
| Tool | riscv-arch-test | Official RISC-V architectural certification tests | Production | [riscv/riscv-arch-test](https://github.com/riscv/riscv-arch-test) | Apache-2.0 (permissive) |
| Tool | riscv-tests | Basic ISA unit tests and benchmarks | Mature | [riscv-software-src/riscv-tests](https://github.com/riscv-software-src/riscv-tests) | BSD-3-Clause (permissive) |
| Tool | riscv-formal | Formal verification framework for RISC-V cores through RVFI | Mature | [YosysHQ/riscv-formal](https://github.com/YosysHQ/riscv-formal) | ISC (permissive) |
| Tool | DiffTest | Co-simulation framework used for XiangShan | Production | [OpenXiangShan/difftest](https://github.com/OpenXiangShan/difftest) | MulanPSL-2.0 (permissive) |
| Tool | RVVI | RISC-V Verification Interface standard for connecting cores to testbenches | Mature | [riscv-verification/RVVI](https://github.com/riscv-verification/RVVI) | None stated (ask the author) (no license) |
| Tool | FORCE-RISCV | Instruction sequence generator, originally from Futurewei | Mature (last push 2023-10) | [openhwfoundation/force-riscv](https://github.com/openhwfoundation/force-riscv) | Apache-2.0 (permissive) |
| Tool | Cascade | CPU fuzzer that builds long valid programs | Research (last push 2024-08) | [comsec-group/cascade-artifacts](https://github.com/comsec-group/cascade-artifacts) | None stated (ask the author) (no license) |

## Formal and equivalence checking

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Kepler Formal | Logic equivalence checking for implementation netlists | In development | [keplertech/kepler-formal](https://github.com/keplertech/kepler-formal) | Apache-2.0 (permissive) |
| Tool | SymbiYosys (sby) | Front-end for formal property checking with Yosys | Production | [YosysHQ/sby](https://github.com/YosysHQ/sby) | ISC (permissive) |
| Tool | EQY | Equivalence checking with Yosys | In development | [YosysHQ/eqy](https://github.com/YosysHQ/eqy) | ISC (permissive) |
| Tool | MCY | Mutation coverage for testbench quality | In development | [YosysHQ/mcy](https://github.com/YosysHQ/mcy) | ISC (permissive) |
| Tool | ABC | Logic synthesis and formal equivalence and model checking engine | Production | [berkeley-abc/abc](https://github.com/berkeley-abc/abc) | Custom permissive (UC Berkeley) (permissive) |
| Tool | Pono | SMT-based model checker | In development | [stanford-centaur/pono](https://github.com/stanford-centaur/pono) | BSD-3-Clause (permissive) |
| Tool | AVR | Word-level hardware model checker | Research | [aman-goel/avr](https://github.com/aman-goel/avr) | GPL-3.0 (strong copyleft) |
| Tool | EBMC / hw-cbmc | Bounded and unbounded model checking with SystemVerilog assertions | In development | [diffblue/hw-cbmc](https://github.com/diffblue/hw-cbmc) | BSD-3-Clause (permissive) |
| Tool | Bitwuzla | SMT solver tuned for bit-vectors | Mature | [bitwuzla/bitwuzla](https://github.com/bitwuzla/bitwuzla) | MIT (permissive) |
| Tool | Z3 | General SMT solver | Production | [Z3Prover/z3](https://github.com/Z3Prover/z3) | MIT (permissive) |
| Tool | Kami | Coq framework for proven-correct hardware | Research | [mit-plv/kami](https://github.com/mit-plv/kami) | MIT (permissive) |

## Waveform viewers and debug

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | GTKWave | Classic waveform viewer | Production | [gtkwave/gtkwave](https://github.com/gtkwave/gtkwave) | GPL-2.0 (strong copyleft) |
| Tool | Surfer | Modern extensible waveform viewer that also runs in the browser | Mature | [gitlab.com/surfer-project/surfer](https://gitlab.com/surfer-project/surfer) | EUPL-1.2 (weak copyleft) |
| Tool | VaporView | Waveform viewer inside VS Code | In development | [Lramseyer/vaporview](https://github.com/Lramseyer/vaporview) | GPL-3.0 (strong copyleft) |
| Tool | Digital JS | Browser visualizer for synthesized circuits | In development | [tilk/digitaljs](https://github.com/tilk/digitaljs) | BSD-2-Clause (permissive) |

## Emulation and FPGA-accelerated simulation

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | FireSim | Cycle-exact FPGA-accelerated simulation on cloud or local FPGAs | Mature | [firesim/firesim](https://github.com/firesim/firesim) | BSD-3-Clause (permissive) |
| Tool | Switchboard | Connects RTL simulation, FPGA emulation and software models | In development | [zeroasiccorp/switchboard](https://github.com/zeroasiccorp/switchboard) | Apache-2.0 (permissive) |
| Tool | multisim | DPI library that splits one simulation across several processes or platforms | In development | [antoinemadec/multisim](https://github.com/antoinemadec/multisim) | GPL-3.0 (strong copyleft) |
