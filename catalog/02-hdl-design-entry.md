# HDLs, HLS, SoC builders and design entry

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Hardware construction languages

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Chisel | Scala-embedded hardware construction language used by Rocket, BOOM and XiangShan | Production | [chipsalliance/chisel](https://github.com/chipsalliance/chisel) | Apache-2.0 (permissive) |
| Tool | SpinalHDL | Scala HDL with a rich library; used for VexRiscv and NaxRiscv | Production | [SpinalHDL/SpinalHDL](https://github.com/SpinalHDL/SpinalHDL) | LGPL (core), MIT (library) (mixed) |
| Tool | Amaranth HDL | Python-based HDL and toolchain, successor to nMigen | Mature | [amaranth-lang/amaranth](https://github.com/amaranth-lang/amaranth) | BSD-2-Clause (permissive) |
| Tool | Migen | Python HDL that LiteX is built on | Mature | [git.m-labs.hk/M-Labs/migen](https://git.m-labs.hk/M-Labs/migen) | BSD-2-Clause (permissive) |
| Tool | Clash | Haskell to VHDL and Verilog compiler | Mature | [clash-lang/clash-compiler](https://github.com/clash-lang/clash-compiler) | BSD-2-Clause (permissive) |
| Tool | Bluespec Compiler (bsc) | Rule-based high-level HDL compiler, formerly commercial | Production | [B-Lang-org/bsc](https://github.com/B-Lang-org/bsc) | BSD-3-Clause (permissive) |
| Tool | Veryl | Modern HDL that emits readable SystemVerilog | In development | [veryl-lang/veryl](https://github.com/veryl-lang/veryl) | Apache-2.0 (permissive) |
| Tool | Spade | Rust-inspired HDL with first-class pipelines | In development | [gitlab.com/spade-lang/spade](https://gitlab.com/spade-lang/spade) | EUPL-1.2 (weak copyleft) |
| Tool | PyMTL3 | Python hardware modeling, generation and test framework | Mature | [pymtl/pymtl3](https://github.com/pymtl/pymtl3) | BSD-3-Clause (permissive) |
| Tool | MyHDL | Python as an HDL | Mature | [myhdl/myhdl](https://github.com/myhdl/myhdl) | LGPL-2.1 (weak copyleft) |
| Tool | DFHDL | Scala dataflow HDL | In development | [DFiantHDL/DFHDL](https://github.com/DFiantHDL/DFHDL) | LGPL-3.0 (weak copyleft) |
| Tool | TL-Verilog resources | Index of open Transaction-Level Verilog projects | In development | [TL-X-org/TL-V_Projects](https://github.com/TL-X-org/TL-V_Projects) | MIT (permissive) |
| Tool | ROHD | Rapid Open Hardware Development framework in Dart from Intel | In development | [intel/rohd](https://github.com/intel/rohd) | BSD-3-Clause (permissive) |
| Tool | Hardcaml | OCaml hardware design library from Jane Street | Production | [janestreet/hardcaml](https://github.com/janestreet/hardcaml) | MIT (permissive) |
| Tool | Filament | HDL whose type system checks pipeline timing | Research | [cucapra/filament](https://github.com/cucapra/filament) | MIT (permissive) |
| Tool | Diplomacy | Parameter negotiation framework for Chisel SoCs | In development | [chipsalliance/diplomacy](https://github.com/chipsalliance/diplomacy) | Apache-2.0 (permissive) |
| Tool | ACT | Asynchronous circuit design language and tools | Research | [asyncvlsi/act](https://github.com/asyncvlsi/act) | GPL-2.0 (strong copyleft) |

## Compiler infrastructure and netlist frameworks

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | CIRCT | MLIR/LLVM-based hardware compiler infrastructure; backend of Chisel | Production | [llvm/circt](https://github.com/llvm/circt) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | Calyx | Intermediate language and compiler for accelerator generators | In development | [calyxir/calyx](https://github.com/calyxir/calyx) | MIT (permissive) |
| Tool | LiveHD | Incremental synthesis and simulation infrastructure | Research | [masc-ucsc/livehd](https://github.com/masc-ucsc/livehd) | BSD-3-Clause (permissive) |
| Tool | Naja | RTL elaboration and netlist analysis and editing framework | In development | [keplertech/naja](https://github.com/keplertech/naja) | Apache-2.0 (permissive) |
| Tool | Yosys | RTL synthesis framework; also the main netlist manipulation engine | Production | [YosysHQ/yosys](https://github.com/YosysHQ/yosys) | ISC (permissive) |

## High-level synthesis

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | XLS | Google HLS toolkit using the DSLX language and C++ | Mature | [google/xls](https://github.com/google/xls) | Apache-2.0 (permissive) |
| Tool | Bambu (PandA) | C/C++ to Verilog HLS research framework, also targets ASIC flows | Mature | [ferrandi/PandA-bambu](https://github.com/ferrandi/PandA-bambu) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | Dynamatic | Dynamically scheduled HLS on MLIR | In development | [EPFL-LAP/dynamatic](https://github.com/EPFL-LAP/dynamatic) | Apache-2.0 WITH LLVM-exception (permissive) |
| Tool | Allo | Python accelerator design and programming framework | In development | [cornell-zhang/allo](https://github.com/cornell-zhang/allo) | Apache-2.0 (permissive) |
| Tool | MatchLib | SystemC/C++ HLS component library from NVIDIA Research | Silicon-proven | [NVlabs/matchlib](https://github.com/NVlabs/matchlib) | Apache-2.0 (permissive) |
| Tool | PipelineC | C-like HDL with automatic pipelining | In development | [JulianKemmerer/PipelineC](https://github.com/JulianKemmerer/PipelineC) | GPL-3.0 (strong copyleft) |
| Tool | hls4ml | Translates trained ML models into HLS for FPGA and ASIC | Mature | [fastmachinelearning/hls4ml](https://github.com/fastmachinelearning/hls4ml) | Apache-2.0 (permissive) |
| Tool | FINN | Quantized neural network dataflow compiler for FPGAs | Mature | [Xilinx/finn](https://github.com/Xilinx/finn) | BSD-3-Clause (permissive) |

## SoC builders, IP packaging and build systems

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Chipyard | Berkeley RISC-V SoC framework: cores, accelerators, simulation, FPGA and VLSI flows | Silicon-proven | [ucb-bar/chipyard](https://github.com/ucb-bar/chipyard) | BSD-3-Clause (permissive) |
| Tool | LiteX | Python SoC builder with DRAM, PCIe, Ethernet and SATA cores | Mature | [enjoy-digital/litex](https://github.com/enjoy-digital/litex) | BSD-2-Clause (permissive) |
| Tool | ESP | Tile-based heterogeneous SoC platform with accelerator integration | Silicon-proven | [sld-columbia/esp](https://github.com/sld-columbia/esp) | Mixed (own code Apache-2.0) (mixed) |
| Tool | OpenPiton | Manycore research framework with coherent NoC | Silicon-proven | [PrincetonUniversity/openpiton](https://github.com/PrincetonUniversity/openpiton) | GPL-2.0 (OpenSPARC parts), BSD-3-Clause (Princeton parts) (mixed) |
| Tool | FuseSoC | HDL package manager and build system | Production | [olofk/fusesoc](https://github.com/olofk/fusesoc) | BSD-2-Clause (permissive) |
| Tool | Edalize | Python abstraction over EDA tools, used by FuseSoC | Production | [olofk/edalize](https://github.com/olofk/edalize) | BSD-2-Clause (permissive) |
| Tool | Bender | Dependency manager for hardware projects, used across PULP | Mature | [pulp-platform/bender](https://github.com/pulp-platform/bender) | Apache-2.0 (permissive) |
| Tool | HDLMake | Makefile generation for multi-tool FPGA projects, from CERN | Mature | [gitlab.com/ohwr/project/hdl-make](https://gitlab.com/ohwr/project/hdl-make) | GPL-3.0-or-later (strong copyleft) |
| Tool | SiliconCompiler | Python build system from RTL to GDS and bitstream | Mature | [siliconcompiler/siliconcompiler](https://github.com/siliconcompiler/siliconcompiler) | Apache-2.0 (permissive) |
| Tool | tsfpga | Scalable FPGA project build and simulation framework | Mature | [tsfpga/tsfpga](https://github.com/tsfpga/tsfpga) | BSD-3-Clause (permissive) |
| Tool | Topwrap | Assembles block designs from existing HDL modules | In development | [antmicro/topwrap](https://github.com/antmicro/topwrap) | Apache-2.0 (permissive) |

## Parsers, linters, formatters and language servers

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | slang-server | SystemVerilog language server built on slang | In development | [hudson-trading/slang-server](https://github.com/hudson-trading/slang-server) | MIT (permissive) |
| Tool | slang | Fast, highly compliant SystemVerilog compiler front-end and linter | Production | [MikePopoloski/slang](https://github.com/MikePopoloski/slang) | MIT (permissive) |
| Tool | sv-elab | SystemVerilog elaborator built on slang; bundled in recent Yosys and used by OpenROAD (formerly yosys-slang) | In development | [povik/sv-elab](https://github.com/povik/sv-elab) | ISC (permissive) |
| Tool | Verible | SystemVerilog linter, formatter and indexer | Mature | [chipsalliance/verible](https://github.com/chipsalliance/verible) | Apache-2.0 (permissive) |
| Tool | Surelog | SystemVerilog preprocessor, parser and elaborator | Mature | [chipsalliance/Surelog](https://github.com/chipsalliance/Surelog) | Apache-2.0 (permissive) |
| Tool | UHDM | Universal Hardware Data Model for exchanging elaborated designs | Mature | [chipsalliance/UHDM](https://github.com/chipsalliance/UHDM) | Apache-2.0 (permissive) |
| Tool | sv2v | SystemVerilog to Verilog converter | Mature | [zachjs/sv2v](https://github.com/zachjs/sv2v) | BSD-3-Clause (permissive) |
| Tool | svlint | Configurable SystemVerilog linter | Mature | [dalance/svlint](https://github.com/dalance/svlint) | MIT (permissive) |
| Tool | svls | SystemVerilog language server | In development | [dalance/svls](https://github.com/dalance/svls) | MIT (permissive) |
| Tool | sv-parser | IEEE 1800-2017 parser library in Rust | Mature | [dalance/sv-parser](https://github.com/dalance/sv-parser) | Apache-2.0 or MIT (permissive) |
| Tool | sv-tests | Compliance test suite comparing SystemVerilog tools | Mature | [chipsalliance/sv-tests](https://github.com/chipsalliance/sv-tests) | ISC (permissive) |
| Tool | Verilog-Mode | Emacs mode with AUTO instantiation, widely used in industry | Production | [veripool/verilog-mode](https://github.com/veripool/verilog-mode) | GPL-3.0 (strong copyleft) |
| Tool | VSG | VHDL style checker and formatter | Mature | [jeremiah-c-leary/vhdl-style-guide](https://github.com/jeremiah-c-leary/vhdl-style-guide) | GPL-3.0 (strong copyleft) |
| Tool | VHDL-LS (rust_hdl) | VHDL language server and parser | Mature | [VHDL-LS/rust_hdl](https://github.com/VHDL-LS/rust_hdl) | MPL-2.0 (weak copyleft) |
| Tool | Pyverilog | Python Verilog parser and dataflow analyzer | Mature | [PyHDI/Pyverilog](https://github.com/PyHDI/Pyverilog) | Apache-2.0 (permissive) |
| Tool | Logisim-evolution | Schematic digital logic editor and simulator for teaching | Mature | [logisim-evolution/logisim-evolution](https://github.com/logisim-evolution/logisim-evolution) | GPL-3.0 (strong copyleft) |
