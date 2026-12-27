# ASIC implementation: synthesis to GDS and signoff

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Complete RTL-to-GDS flows

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | RustEDA | Collection of chip design tools written in Rust for fast checks inside design loops | Early stage | [lab-emi/RustEDA](https://github.com/lab-emi/RustEDA) | Apache-2.0 (permissive) |
| Tool | ChipLeap | Goes from an AI workload or your RTL to an IHP SG13G2 layout, with an MCP server | Early stage | [danieltyukov/chipleap](https://github.com/danieltyukov/chipleap) | MIT (permissive) |
| Tool | LanEx | Browser cockpit and IDE for the LibreLane flow | In development | [lanex-eda/lanex](https://github.com/lanex-eda/lanex) | Apache-2.0 (permissive) |
| Tool | OpenROAD | Integrated floorplan, placement, CTS, routing, timing and IR analysis application | Production | [The-OpenROAD-Project/OpenROAD](https://github.com/The-OpenROAD-Project/OpenROAD) | BSD-3-Clause (permissive) |
| Tool | OpenROAD-flow-scripts | Reference RTL-to-GDS flow for several PDKs | Production | [The-OpenROAD-Project/OpenROAD-flow-scripts](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts) | BSD-3-Clause; tools and platforms differ (mixed) |
| Tool | LibreLane | Successor to OpenLane, the usual flow for open shuttles | Production | [librelane/librelane](https://github.com/librelane/librelane) | Apache-2.0 (permissive) |
| Tool | OpenLane (classic) | Original flow; use LibreLane for new work | Silicon-proven | [The-OpenROAD-Project/OpenLane](https://github.com/The-OpenROAD-Project/OpenLane) | Apache-2.0 (permissive) |
| Tool | SiliconCompiler flow | Python-driven RTL-to-GDS with several PDK targets | Mature | [siliconcompiler/siliconcompiler](https://github.com/siliconcompiler/siliconcompiler) | Apache-2.0 (permissive) |
| Tool | Hammer | Flow abstraction over commercial and open tools | Silicon-proven | [ucb-bar/hammer](https://github.com/ucb-bar/hammer) | BSD-3-Clause (permissive) |
| Tool | mflowgen | Modular ASIC flow generator | Silicon-proven | [mflowgen/mflowgen](https://github.com/mflowgen/mflowgen) | BSD-3-Clause (permissive) |
| Tool | iEDA | Netlist-to-GDS toolchain from China's OSCC | Silicon-proven | [OSCC-Project/iEDA](https://github.com/OSCC-Project/iEDA) | MulanPSL-2.0 (permissive) |
| Tool | ORFS bazel rules | Bazel rules around OpenROAD-flow-scripts | In development | [The-OpenROAD-Project/bazel-orfs](https://github.com/The-OpenROAD-Project/bazel-orfs) | BSD-3-Clause (permissive) |
| Tool | Coriolis | Place and route from Sorbonne LIP6, independent of OpenROAD | Mature | [lip6/coriolis](https://github.com/lip6/coriolis) | GPL-2.0 (strong copyleft) |
| Tool | Qflow | Older digital flow for mature nodes | Silicon-proven (last push 2024-10) | [RTimothyEdwards/qflow](https://github.com/RTimothyEdwards/qflow) | None stated (ask the author) (no license) |

## Synthesis and logic optimization

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Takahe | SystemVerilog, VHDL and ABEL-HDL synthesis to SKY130 cells or iCE40 | Early stage | [Zaneham/takahe](https://github.com/Zaneham/takahe) | MPL-2.0 (weak copyleft) |
| Tool | Yosys synthesis | RTL synthesis for ASIC and FPGA | Production | [YosysHQ/yosys](https://github.com/YosysHQ/yosys) | ISC (permissive) |
| Tool | ABC mapper | Technology mapping and logic optimization | Production | [berkeley-abc/abc](https://github.com/berkeley-abc/abc) | Custom permissive (UC Berkeley) (permissive) |
| Tool | mockturtle | Logic network library from EPFL | Research | [lsils/mockturtle](https://github.com/lsils/mockturtle) | MIT (permissive) |
| Tool | Lighter | Automatic clock gating for Yosys | In development | [AUCOHL/Lighter](https://github.com/AUCOHL/Lighter) | Apache-2.0 (permissive) |

## Placement, clock tree and routing

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | DREAMPlace | GPU-accelerated global placement | Research | [limbo018/DREAMPlace](https://github.com/limbo018/DREAMPlace) | BSD-3-Clause (permissive) |
| Tool | Circuit Training | Reinforcement learning macro placement | Research | [google-research/circuit_training](https://github.com/google-research/circuit_training) | Apache-2.0 (permissive) |
| Tool | MacroPlacement | Open benchmarks and evaluation of macro placers | Research | [TILOS-AI-Institute/MacroPlacement](https://github.com/TILOS-AI-Institute/MacroPlacement) | BSD-3-Clause (permissive) |
| Tool | RePlAce (in OpenROAD) | Global placer, now part of OpenROAD | Mature (archived) | [The-OpenROAD-Project/RePlAce](https://github.com/The-OpenROAD-Project/RePlAce) | BSD-3-Clause (permissive) |
| Tool | TritonRoute (in OpenROAD) | Detailed router, now part of OpenROAD | Mature (archived) | [The-OpenROAD-Project/TritonRoute](https://github.com/The-OpenROAD-Project/TritonRoute) | BSD-3-Clause (permissive) |
| Tool | CUGR | Global router | Research (last push 2023-02) | [cuhk-eda/cu-gr](https://github.com/cuhk-eda/cu-gr) | Custom permissive (BSD style) (permissive) |
| Tool | Dr. CU | Detailed router | Research (last push 2023-03) | [cuhk-eda/dr-cu](https://github.com/cuhk-eda/dr-cu) | Custom permissive (BSD style) (permissive) |

## Timing, power and extraction

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | OpenSTA | Gate-level static timing analyzer with SDC, Liberty and SPEF | Production | [parallaxsw/OpenSTA](https://github.com/parallaxsw/OpenSTA) | GPL-3.0 (strong copyleft) |
| Tool | OpenTimer | Parallel static timing analyzer | Mature | [OpenTimer/OpenTimer](https://github.com/OpenTimer/OpenTimer) | MIT (permissive) |
| Tool | OpenRCX (in OpenROAD) | Parasitic extraction, in src/rcx | Mature | [The-OpenROAD-Project/OpenROAD](https://github.com/The-OpenROAD-Project/OpenROAD) | BSD-3-Clause (permissive) |
| Tool | PDNSim / PSM (in OpenROAD) | Static IR drop analysis, in src/psm | Mature | [The-OpenROAD-Project/OpenROAD](https://github.com/The-OpenROAD-Project/OpenROAD) | BSD-3-Clause (permissive) |
| Tool | KPEX | Parasitic extraction for KLayout, with 2.5D and field solver engines | In development | [iic-jku/kpex](https://github.com/iic-jku/kpex) | GPL-3.0 (strong copyleft) |

## Physical verification

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | KLayout DRC and LVS | Scripted DRC and LVS decks for the open PDKs | Production | [KLayout/klayout](https://github.com/KLayout/klayout) | GPL-3.0 (strong copyleft) |
| Tool | Magic DRC and extraction | DRC and device extraction | Production | [RTimothyEdwards/magic](https://github.com/RTimothyEdwards/magic) | Custom permissive (UC Berkeley) (permissive) |
| Tool | Netgen | LVS netlist comparison | Production | [RTimothyEdwards/netgen](https://github.com/RTimothyEdwards/netgen) | GPL-1.0 (strong copyleft) |
| Tool | CVC | Circuit validity checker for ERC, leakage and ESD errors | Silicon-proven | [d-m-bailey/cvc](https://github.com/d-m-bailey/cvc) | GPL-3.0 (strong copyleft) |
| Tool | SiliWiz | Interactive browser tool showing how layout becomes devices | Educational | [TinyTapeout/siliwiz](https://github.com/TinyTapeout/siliwiz) | Apache-2.0 (permissive) |
| Tool | OpenDRC | GPU-accelerated DRC engine | Research (last push 2023-09) | [opendrc/opendrc](https://github.com/opendrc/opendrc) | MIT (permissive) |
| Tool | gds3d | 3D layout viewer | Mature (last push 2024-08) | [trilomix/GDS3D](https://github.com/trilomix/GDS3D) | GPL-2.0 (strong copyleft) |

## Design for test

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Fault | Scan insertion, ATPG and JTAG for open flows | Mature | [AUCOHL/Fault](https://github.com/AUCOHL/Fault) | Apache-2.0 (permissive) |
| Tool | OpenROAD DFT | Scan replacement and stitching, in src/dft | In development | [The-OpenROAD-Project/OpenROAD](https://github.com/The-OpenROAD-Project/OpenROAD) | BSD-3-Clause (permissive) |
| Tool | FAN ATPG | Stuck-at and transition ATPG with fault simulation | Research | [NTU-LaDS-II/FAN_ATPG](https://github.com/NTU-LaDS-II/FAN_ATPG) | MIT (permissive) |
| Tool | Quaigh | Logic simplification and ATPG tool | Research | [Coloquinte/quaigh](https://github.com/Coloquinte/quaigh) | Apache-2.0 (permissive) |
| Tool | Atalanta | Combinational stuck-at ATPG | Research (last push 2024-05) | [hsluoyz/Atalanta](https://github.com/hsluoyz/Atalanta) | None stated (ask the author) (no license) |

## Chip-level harnesses and padframes

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | wafer.space project template | GF180MCU full-chip template with LibreLane | In development | [wafer-space/gf180mcu-project-template](https://github.com/wafer-space/gf180mcu-project-template) | Apache-2.0 (permissive) |
| IP | Caravel | SKY130 SoC harness with padframe and management core | Silicon-proven | [chipfoundry/caravel](https://github.com/chipfoundry/caravel) | Apache-2.0 (permissive) |
| IP | Croc SoC | Educational PULP SoC with full open flow on IHP130 | Silicon-proven | [pulp-platform/croc](https://github.com/pulp-platform/croc) | SHL-0.51 (permissive) |
| IP | Tiny Tapeout Verilog template | Starter template for a Tiny Tapeout design | Production | [TinyTapeout/ttsky-verilog-template](https://github.com/TinyTapeout/ttsky-verilog-template) | Apache-2.0 (permissive) |
| Tool | padring | Padring generator | Mature (last push 2023-05) | [YosysHQ/padring](https://github.com/YosysHQ/padring) | ISC (permissive) |
