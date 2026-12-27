# FPGA toolchains, fabrics and boards

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Place, route and bitstream tools

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Reticle | VHDL and Verilog compiler in Rust with simulation, formal, and FPGA place and route | Early stage | [KarpelesLab/reticle](https://github.com/KarpelesLab/reticle) | MIT (permissive) |
| Tool | OSS CAD Suite | Nightly prebuilt bundle of Yosys, nextpnr, simulators and formal tools; start here | Production | [YosysHQ/oss-cad-suite-build](https://github.com/YosysHQ/oss-cad-suite-build) | ISC (permissive) |
| Tool | Yosys for FPGA | Synthesis for iCE40, ECP5, Nexus, Gowin, Xilinx and others | Production | [YosysHQ/yosys](https://github.com/YosysHQ/yosys) | ISC (permissive) |
| Tool | nextpnr | Portable timing-driven FPGA place and route | Production | [YosysHQ/nextpnr](https://github.com/YosysHQ/nextpnr) | ISC (permissive) |
| Tool | VTR (VPR) | Academic FPGA architecture exploration and CAD flow | Mature | [verilog-to-routing/vtr-verilog-to-routing](https://github.com/verilog-to-routing/vtr-verilog-to-routing) | MIT (permissive) |
| Tool | F4PGA | Flow for Xilinx 7-series, iCE40 and QuickLogic, formerly SymbiFlow | Mature | [chipsalliance/f4pga](https://github.com/chipsalliance/f4pga) | Apache-2.0 (permissive) |
| Tool | RapidWright | AMD framework for custom Vivado implementation tools; needs Vivado device data | Mature | [Xilinx/RapidWright](https://github.com/Xilinx/RapidWright) | Apache-2.0, with Xilinx EULA for API library (mixed) |
| Tool | openXC7 | nextpnr-based flow for Xilinx 7-series | In development | [openXC7/toolchain-installer](https://github.com/openXC7/toolchain-installer) | BSD-3-Clause (permissive) |
| Tool | DREAMPlaceFPGA | GPU-accelerated FPGA placement | Research | [rachelselinar/DREAMPlaceFPGA](https://github.com/rachelselinar/DREAMPlaceFPGA) | BSD-3-Clause (permissive) |

## Device databases

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Project IceStorm | Lattice iCE40 bitstream documentation and tools | Production | [YosysHQ/icestorm](https://github.com/YosysHQ/icestorm) | ISC (permissive) |
| Tool | Project Trellis | Lattice ECP5 database | Production | [YosysHQ/prjtrellis](https://github.com/YosysHQ/prjtrellis) | ISC (permissive) |
| Tool | Project Oxide | Lattice Nexus database | Mature | [gatecat/prjoxide](https://github.com/gatecat/prjoxide) | ISC (permissive) |
| Tool | Project Apicula | Gowin database | Mature | [YosysHQ/apicula](https://github.com/YosysHQ/apicula) | MIT (permissive) |
| Tool | Project X-Ray | Xilinx 7-series database | Mature | [f4pga/prjxray](https://github.com/f4pga/prjxray) | ISC (permissive) |
| Tool | Project Peppercorn | Cologne Chip GateMate database | In development | [YosysHQ/prjpeppercorn](https://github.com/YosysHQ/prjpeppercorn) | ISC (permissive) |
| Tool | Mistral | Intel Cyclone V database | Research | [Ravenslofty/mistral](https://github.com/Ravenslofty/mistral) | BSD-3-Clause (permissive) |
| Tool | Project U-Ray | Xilinx UltraScale+ database, incomplete | Research (last push 2022-02) | [f4pga/prjuray](https://github.com/f4pga/prjuray) | Apache-2.0 (permissive) |

## Embedded and open FPGA fabrics

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | Aegis | Open FPGA family targeting GF180 and SKY130 | Early stage | [LilithSemi/aegis](https://github.com/LilithSemi/aegis) | Apache-2.0 (permissive) |
| IP | Greyhound | RISC-V SoC with embedded FPGA on IHP SG13G2, taped out | Research | [mole99/greyhound-ihp](https://github.com/mole99/greyhound-ihp) | Apache-2.0 (permissive) |
| Tool | FABulous | Embedded FPGA fabric generator with matching CAD | Silicon-proven | [FPGA-Research/FABulous](https://github.com/FPGA-Research/FABulous) | Apache-2.0 (permissive) |
| Tool | OpenFPGA | FPGA IP generator with Verilog-to-bitstream flow | Silicon-proven | [lnis-uofu/OpenFPGA](https://github.com/lnis-uofu/OpenFPGA) | MIT (permissive) |
| Tool | Logik | Zero ASIC open FPGA toolchain on VPR and Yosys | In development | [siliconcompiler/logik](https://github.com/siliconcompiler/logik) | Apache-2.0 (permissive) |
| Tool | PRGA | Princeton Reconfigurable Gate Array builder | Research (last push 2024-08) | [PrincetonUniversity/prga](https://github.com/PrincetonUniversity/prga) | BSD-3-Clause (permissive) |

## Programming, IDEs and project tooling

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | openFPGALoader | Universal programmer for most vendors and cables | Production | [trabucayre/openFPGALoader](https://github.com/trabucayre/openFPGALoader) | Apache-2.0 (permissive) |
| Tool | Apio | Simple command-line toolbox for open FPGA boards | Mature | [FPGAwars/apio](https://github.com/FPGAwars/apio) | GPL-3.0 (strong copyleft) |
| Tool | Icestudio | Visual editor for open FPGA boards | Mature | [FPGAwars/icestudio](https://github.com/FPGAwars/icestudio) | GPL-2.0 (strong copyleft) |
| Tool | LiteX-Boards | Board support for hundreds of FPGA boards | Mature | [litex-hub/litex-boards](https://github.com/litex-hub/litex-boards) | BSD-2-Clause (permissive) |

## Datacenter FPGA shells

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | AWS FPGA HDK | Shell, SDK and examples for AWS F2 instances; needs Vivado | Production | [aws/aws-fpga](https://github.com/aws/aws-fpga) | Apache-2.0 (permissive) |
| Tool | XRT | AMD runtime for FPGA and AI Engine accelerators | Production | [Xilinx/XRT](https://github.com/Xilinx/XRT) | Apache-2.0 (user space), GPL-2.0 (kernel) (mixed) |
| Tool | OPAE | Intel and Altera FPGA host software | Production | [OFS/opae-sdk](https://github.com/OFS/opae-sdk) | BSD-3-Clause (permissive) |

## Open hardware boards and examples

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | ULX3S | ECP5 development board | Production | [emard/ulx3s](https://github.com/emard/ulx3s) | MIT (permissive) |
| IP | iCEBreaker | iCE40 teaching board | Production | [codeberg.org/icebreaker-fpga/icebreaker](https://codeberg.org/icebreaker-fpga/icebreaker) |  (permissive) |
| IP | Project F | FPGA graphics and design tutorials | Educational | [projf/projf-explore](https://github.com/projf/projf-explore) | MIT (permissive) |
| IP | MiSTer | Retro-computing FPGA platform | Production | [MiSTer-devel/Main_MiSTer](https://github.com/MiSTer-devel/Main_MiSTer) | GPL-3.0 (strong copyleft) |
| IP | OrangeCrab | ECP5 board in Feather format | Mature (last push 2024-11) | [orangecrab-fpga/orangecrab-hardware](https://github.com/orangecrab-fpga/orangecrab-hardware) | CERN-OHL-1.2 (hardware), MIT (gateware) (mixed) |
