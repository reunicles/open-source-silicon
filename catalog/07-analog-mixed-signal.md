# Analog, mixed-signal and RF

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Circuit simulators and device models

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | neospice | SPICE engine for C++, Python and the browser | Early stage | [razorback16/neospice](https://github.com/razorback16/neospice) | MIT (permissive) |
| Tool | ngspice | Standard open SPICE simulator with OpenVAF and XSPICE mixed-signal support | Production | [sourceforge.net/projects/ngspice](https://sourceforge.net/projects/ngspice/) | BSD-3-Clause (mostly) (permissive) |
| Tool | Xyce | Sandia parallel SPICE simulator for very large circuits | Production | [Xyce/Xyce](https://github.com/Xyce/Xyce) | GPL-3.0 (strong copyleft) |
| Tool | VACASK | Modern analog simulator using OpenVAF models | In development | [codeberg.org/arpadbuermen/VACASK](https://codeberg.org/arpadbuermen/VACASK) | AGPL-3.0 (strong copyleft) |
| Tool | OpenVAF-reloaded | Maintained Verilog-A compiler for compact models | In development | [OpenVAF/OpenVAF-Reloaded](https://github.com/OpenVAF/OpenVAF-Reloaded) | GPL-3.0 (strong copyleft) |
| Tool | Qucs-S | GUI circuit simulator over ngspice, Xyce and SPICE OPUS | Mature | [ra3xdh/qucs_s](https://github.com/ra3xdh/qucs_s) | GPL-2.0 (strong copyleft) |
| Tool | Gnucap | Mixed-signal simulator with growing Verilog-AMS support | Mature | [gnucap/gnucap](https://github.com/gnucap/gnucap) | GPL-3.0 (strong copyleft) |
| Tool | PySpice | Python interface to ngspice and Xyce | Mature | [PySpice-org/PySpice](https://github.com/PySpice-org/PySpice) | GPL-3.0 (strong copyleft) |
| Tool | spicelib | Python automation for LTspice, ngspice, Qspice and Xyce | In development | [nunobrum/spicelib](https://github.com/nunobrum/spicelib) | GPL-3.0 (strong copyleft) |
| Tool | CACE | Automatic characterization of analog circuits against specs | In development | [fossi-foundation/cace](https://github.com/fossi-foundation/cace) | Apache-2.0 (permissive) |

## Schematic, layout and custom design entry

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | Undine | Web-based analog design environment with an API shared by people, scripts and AI agents | Early stage | [kadomoto-lab/undine-eda](https://github.com/kadomoto-lab/undine-eda) | Apache-2.0 (permissive) |
| Tool | IC Design Studio | Desktop workspace for schematics, SPICE and RTL simulation, and implementation | Early stage | [jonahsaunders/IC-Design-Studio](https://github.com/jonahsaunders/IC-Design-Studio) | GPL-3.0 (strong copyleft) |
| Tool | Xschem | Schematic editor used by most open analog tapeouts | Production | [StefanSchippers/xschem](https://github.com/StefanSchippers/xschem) | GPL-2.0-or-later (strong copyleft) |
| Tool | KLayout | Layout viewer and editor with scripting, DRC and LVS | Production | [KLayout/klayout](https://github.com/KLayout/klayout) | GPL-3.0 (strong copyleft) |
| Tool | Magic | Layout editor with interactive DRC and extraction | Production | [RTimothyEdwards/magic](https://github.com/RTimothyEdwards/magic) | Custom permissive (UC Berkeley) (permissive) |
| Tool | gdsfactory | Python layout for photonics, analog, quantum and MEMS | Production | [gdsfactory/gdsfactory](https://github.com/gdsfactory/gdsfactory) | Apache-2.0 (permissive) |
| Tool | IIC-OSIC-TOOLS | Docker image with the open analog and digital tools and PDKs preinstalled | Production | [iic-jku/IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) | Apache-2.0 (permissive) |
| Tool | gdstk | Fast GDSII and OASIS library | Mature (archived) | [heitzmann/gdstk](https://github.com/heitzmann/gdstk) | BSL-1.0 (permissive) |

## Analog generators, sizing and layout automation

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | ALIGN | Analog layout generation from SPICE netlists | Research | [ALIGN-analoglayout/ALIGN-public](https://github.com/ALIGN-analoglayout/ALIGN-public) | BSD-3-Clause (permissive) |
| Tool | BAG3 | Berkeley Analog Generator framework | Silicon-proven (last push 2022-12) | [ucb-art/BAG_framework](https://github.com/ucb-art/BAG_framework) | BSD-3-Clause (permissive) |
| Tool | OpenFASOC | Generators for temperature sensors, LDOs and other analog blocks | Silicon-proven | [idea-fasoc/OpenFASOC](https://github.com/idea-fasoc/OpenFASOC) | Apache-2.0 (permissive) |
| Tool | Glayout | PDK-agnostic analog layout generator from the OpenFASOC team | In development | [ReaLLMASIC/gLayout](https://github.com/ReaLLMASIC/gLayout) | MIT (permissive) |
| Tool | LayGO2 | Template and grid based layout generator | Research | [niftylab/laygo2](https://github.com/niftylab/laygo2) | BSD-3-Clause (permissive) |
| Tool | OpenPCells | Technology-independent parametric layout generator | In development | [patrickschulz/openPCells](https://github.com/patrickschulz/openPCells) | GPL-3.0 (strong copyleft) |
| Tool | gmid | gm/ID sizing toolkit | In development | [medwatt/gmid](https://github.com/medwatt/gmid) | Apache-2.0 (permissive) |
| Tool | HDL21 | Analog hardware description library in Python | In development | [dan-fritchman/Hdl21](https://github.com/dan-fritchman/Hdl21) | BSD-3-Clause (permissive) |
| Tool | MAGICAL | Machine-generated analog layout | Research (last push 2024-04) | [magical-eda/MAGICAL](https://github.com/magical-eda/MAGICAL) | BSD-3-Clause (permissive) |
| Tool | AutoCkt | Reinforcement learning for analog sizing | Research (last push 2023-06) | [ksettaluri6/AutoCkt](https://github.com/ksettaluri6/AutoCkt) | None stated (ask the author) (no license) |

## Analog, mixed-signal and RF IP

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | SG13G2 fractional-N PLL | 2.4 GHz delta-sigma fractional-N PLL | Early stage | [Manimohan05/SG13G2_2.4GHz_LC_VCO_FPLL](https://github.com/Manimohan05/SG13G2_2.4GHz_LC_VCO_FPLL) | Apache-2.0 (permissive) |
| IP | Caravel analog | Analog user-area template for the Caravel harness | Silicon-proven | [efabless/caravel_user_project_analog](https://github.com/efabless/caravel_user_project_analog) | Apache-2.0 (permissive) |
| IP | IHP analog academy | Analog IC design course with bandgap, OTA and SAR ADC designs on SG13G2 | In development | [IHP-GmbH/IHP-AnalogAcademy](https://github.com/IHP-GmbH/IHP-AnalogAcademy) | Apache-2.0 (permissive) |
| IP | aicex | Advanced integrated circuits course with SAR ADC and other blocks | Educational | [wulffern/aicex](https://github.com/wulffern/aicex) | MIT (permissive) |
| Tool | OpenRAM | SRAM compiler for SKY130, GF180 and FreePDK45 | Silicon-proven | [VLSIDA/OpenRAM](https://github.com/VLSIDA/OpenRAM) | BSD-3-Clause (permissive) |
| IP | Chipalooza test chip 1 | Bandgaps, LDOs, oscillators, comparators and op-amps from the 2024 SKY130 analog challenge | Research | [RTimothyEdwards/chipalooza_projects_1](https://github.com/RTimothyEdwards/chipalooza_projects_1) | Apache-2.0 (permissive) |
| Tool | PyBERT link model | Serial link bit-error-rate and equalizer explorer | In development | [capn-freako/PyBERT](https://github.com/capn-freako/PyBERT) | BSD-3-Clause (permissive) |
| IP | OpenSERDES | Synthesizable low-speed SerDes on SKY130 | Research (last push 2022-03) | [SparcLab/OpenSERDES](https://github.com/SparcLab/OpenSERDES) | GPL-3.0 (strong copyleft) |
| IP | SKY130 SAR ADC | 12-bit fully differential asynchronous SAR ADC | Research (last push 2023-06) | [w32agobot/SKY130_SAR-ADC](https://github.com/w32agobot/SKY130_SAR-ADC) | Apache-2.0 (permissive) |

## RF and electromagnetics

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | gds2palace | GDSII to Palace EM simulation flow for IHP | In development | [VolkerMuehlhaus/gds2palace_ihp_sg13g2](https://github.com/VolkerMuehlhaus/gds2palace_ihp_sg13g2) | GPL-3.0 (strong copyleft) |
| Tool | openEMS | FDTD electromagnetic field solver | Production | [thliebig/openEMS](https://github.com/thliebig/openEMS) | GPL-3.0 (strong copyleft) |
| Tool | Palace | Parallel 3D finite-element EM solver from AWS | In development | [awslabs/palace](https://github.com/awslabs/palace) | Apache-2.0 (permissive) |
| Tool | scikit-rf | RF network analysis in Python | Production | [scikit-rf/scikit-rf](https://github.com/scikit-rf/scikit-rf) | BSD-3-Clause (permissive) |
| Tool | FastHenry / FastCap | Inductance extraction; companion FastCap for capacitance | Mature | [ediloren/FastHenry2](https://github.com/ediloren/FastHenry2) | None stated (ask the author) (no license) |

## Silicon photonics

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | SiEPIC EBeam PDK | Photonics PDK for e-beam lithography with KLayout | Silicon-proven | [SiEPIC/SiEPIC_EBeam_PDK](https://github.com/SiEPIC/SiEPIC_EBeam_PDK) | MIT (permissive) |
| Tool | SiEPIC-Tools | KLayout package for photonic layout, verification and simulation | Mature | [SiEPIC/SiEPIC-Tools](https://github.com/SiEPIC/SiEPIC-Tools) | MIT (permissive) |
| Tool | Meep | FDTD solver for photonics | Production | [NanoComp/meep](https://github.com/NanoComp/meep) | GPL-2.0 (strong copyleft) |
| Tool | CORNERSTONE PDK | gdsfactory PDK for the CORNERSTONE photonics foundry | In development | [gdsfactory/cspdk](https://github.com/gdsfactory/cspdk) | MIT (permissive) |
