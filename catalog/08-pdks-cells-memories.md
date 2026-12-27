# PDKs, standard cells, memories and I/O

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Manufacturable open PDKs

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | ICsprout 55 | 55 nm CMOS open PDK; its README allows small-batch test tapeouts only and prohibits commercial mass production | In development | [openecos-projects/icsprout55-pdk](https://github.com/openecos-projects/icsprout55-pdk) | Apache-2.0 (permissive) |
| IP | TR-1um | 1 um open process from Tokai Rika, through OpenSUSI | In development | [OpenSUSI/TR-1um](https://github.com/OpenSUSI/TR-1um) | Apache-2.0 (permissive) |
| IP | SKY130 PDK | SkyWater 130 nm CMOS | Silicon-proven | [google/skywater-pdk](https://github.com/google/skywater-pdk) | Apache-2.0 (permissive) |
| IP | GF180MCU | GlobalFoundries 180 nm MCU process | Silicon-proven (last push 2023-05) | [google/gf180mcu-pdk](https://github.com/google/gf180mcu-pdk) | Apache-2.0 (permissive) |
| IP | GF180MCU (wafer.space fork) | Temporary development fork of the GF180MCU D variant for wafer.space work | In development | [wafer-space/gf180mcu](https://github.com/wafer-space/gf180mcu) | Apache-2.0 (permissive) |
| IP | IHP SG13G2 | 130 nm SiGe BiCMOS with RF devices | Silicon-proven | [IHP-GmbH/IHP-Open-PDK](https://github.com/IHP-GmbH/IHP-Open-PDK) | Apache-2.0 (permissive) |
| Tool | open_pdks | Installs PDKs for open tools | Production | [fossi-foundation/open-pdks](https://github.com/fossi-foundation/open-pdks) | Apache-2.0 (permissive) |
| Tool | Ciel | PDK version manager, successor to Volare | Mature | [fossi-foundation/ciel](https://github.com/fossi-foundation/ciel) | Apache-2.0 (permissive) |

## Predictive and academic PDKs (not manufacturable)

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | OpenPDK (Tsinghua) | SDK for building synthetic PDKs for Virtuoso, Spectre and Calibre, with a teaching kit and six mock CMOS kits from 180 to 28 nm; not the open_pdks installer | Research | [ted-team/openpdk](https://github.com/ted-team/openpdk) | MIT (permissive) |
| IP | MATRIX CFET A5 | Complementary-FET standard cell PDK with backside power, from Georgia Tech | Research | [MATRIX-PDK/MATRIX-PDK-CFET-A5-V1](https://github.com/MATRIX-PDK/MATRIX-PDK-CFET-A5-V1) | MATRIX-PDK Academic License (non-commercial) |
| IP | ASAP7 | Predictive 7 nm FinFET PDK, the usual advanced-node benchmark | Research | [The-OpenROAD-Project/asap7](https://github.com/The-OpenROAD-Project/asap7) | BSD-3-Clause (permissive) |
| IP | FreePDK45 / Nangate45 | Predictive 45 nm PDK used for benchmarks | Research | [eda.ncsu.edu/freepdk/freepdk45](https://eda.ncsu.edu/freepdk/freepdk45/) | Apache-2.0; bundled cell libraries differ (mixed) |
| IP | FreePDK15 | Predictive 15 nm FinFET PDK | Research | [eda.ncsu.edu/freepdk/freepdk15](https://eda.ncsu.edu/freepdk/freepdk15/) | BSD-3-Clause; design rule kit CC-BY-NC-SA-4.0 (non-commercial) |
| IP | FreePDK3 | Predictive 3 nm nanosheet PDK | Research (last push 2021-08) | [ncsu-eda/FreePDK3](https://github.com/ncsu-eda/FreePDK3) | BSD-3-Clause (permissive) |

## Standard cells and I/O

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | SKY130 high-density cells | Main digital library for SKY130 | Silicon-proven (last push 2023-02) | [google/skywater-pdk-libs-sky130_fd_sc_hd](https://github.com/google/skywater-pdk-libs-sky130_fd_sc_hd) | Apache-2.0 (permissive) |
| IP | GF180MCU 7-track cells | Digital library for GF180MCU | Silicon-proven (last push 2022-12) | [google/globalfoundries-pdk-libs-gf180mcu_fd_sc_mcu7t5v0](https://github.com/google/globalfoundries-pdk-libs-gf180mcu_fd_sc_mcu7t5v0) | Apache-2.0 (permissive) |
| IP | GF180MCU I/O | I/O and periphery cells | Silicon-proven (last push 2022-12) | [google/globalfoundries-pdk-libs-gf180mcu_fd_io](https://github.com/google/globalfoundries-pdk-libs-gf180mcu_fd_io) | Apache-2.0 (permissive) |
| Tool | lctime (LibreCell) | Standard cell characterization | Research | [codeberg.org/librecell/lctime](https://codeberg.org/librecell/lctime) | AGPL-3.0 / CERN-OHL (strong copyleft) |
| Tool | CharLib | Standard cell characterizer using ngspice or Xyce | In development | [stineje/CharLib](https://github.com/stineje/CharLib) | GPL-2.0 (strong copyleft) |
| Tool | Libretto | Standard cell characterizer | In development | [snishizawa/libretto](https://github.com/snishizawa/libretto) | GPL-2.0 (strong copyleft) |
| IP | lambdalib | Technology-independent wrappers for cells, I/O and memories | In development | [siliconcompiler/lambdalib](https://github.com/siliconcompiler/lambdalib) | MIT (permissive) |

## Memory compilers

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | OpenFinRAM | SRAM compiler for the predictive ASAP7 PDK | Early stage | [shao-chien-lu/OpenFinRAM](https://github.com/shao-chien-lu/OpenFinRAM) | BSD-3-Clause (permissive) |
| Tool | OpenRAM compiler | SRAM and ROM compiler | Silicon-proven | [VLSIDA/OpenRAM](https://github.com/VLSIDA/OpenRAM) | BSD-3-Clause (permissive) |
| Tool | DFFRAM | Standard-cell based RAM and register file compiler | Silicon-proven | [AUCOHL/DFFRAM](https://github.com/AUCOHL/DFFRAM) | Apache-2.0 (permissive) |
| IP | GF180MCU SRAM macros | Foundry SRAM macros | Silicon-proven (last push 2023-04) | [google/globalfoundries-pdk-ip-gf180mcu_fd_ip_sram](https://github.com/google/globalfoundries-pdk-ip-gf180mcu_fd_ip_sram) | Apache-2.0 (permissive) |
| IP | SRAM22 | SRAM generator for SKY130 | Silicon-proven | [ucb-substrate/sram22](https://github.com/ucb-substrate/sram22) | BSD-3-Clause (permissive) |
| Tool | Lake | Generator for streaming memory hierarchies | Research | [StanfordAHA/lake](https://github.com/StanfordAHA/lake) | BSD-3-Clause (permissive) |
| Tool | bsg_fakeram | Black-box SRAM views for flow experiments | Mature (last push 2023-01) | [bespoke-silicon-group/bsg_fakeram](https://github.com/bespoke-silicon-group/bsg_fakeram) | BSD-3-Clause (permissive) |
