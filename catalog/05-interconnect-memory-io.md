# Digital IP: interconnect, memory, I/O and chiplet links

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## On-chip buses and NoCs

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | taxi | AXI, Ethernet and PCIe SystemVerilog library, successor to the verilog-* series | FPGA-proven | [fpganinja/taxi](https://github.com/fpganinja/taxi) | CERN-OHL-S-2.0 (strong copyleft) |
| IP | PULP AXI | AXI4 crossbars, converters and verification components | Silicon-proven | [pulp-platform/axi](https://github.com/pulp-platform/axi) | SHL-0.51 (permissive) |
| IP | PULP APB | APB interconnect and helpers | Silicon-proven | [pulp-platform/apb](https://github.com/pulp-platform/apb) | SHL-0.51 (permissive) |
| IP | PULP OBI | Open Bus Interface components | Silicon-proven | [pulp-platform/obi](https://github.com/pulp-platform/obi) | SHL-0.51 (permissive) |
| IP | FlooNoC | Wide, low-overhead NoC with AXI4 interfaces | Mature | [pulp-platform/FlooNoC](https://github.com/pulp-platform/FlooNoC) | Apache-2.0 (permissive) |
| IP | Constellation | Chisel generator for irregular NoCs | In development | [ucb-bar/constellation](https://github.com/ucb-bar/constellation) | BSD-3-Clause (permissive) |
| IP | ProNoC | NoC-based manycore generator with GUI | FPGA-proven | [amonemi/ProNoC](https://github.com/amonemi/ProNoC) | SHL-2.1 (permissive) |
| IP | verilog-axi | AXI4 and AXI-Lite components; superseded by taxi | FPGA-proven | [alexforencich/verilog-axi](https://github.com/alexforencich/verilog-axi) | MIT (permissive) |
| IP | verilog-axis | AXI-Stream components; superseded by taxi | FPGA-proven | [alexforencich/verilog-axis](https://github.com/alexforencich/verilog-axis) | MIT (permissive) |
| IP | axi-crossbar | Parametric AXI4 crossbar | Mature | [dpretet/axi-crossbar](https://github.com/dpretet/axi-crossbar) | MIT (permissive) |
| IP | wb2axip | Formally verified bus bridges and AXI cores | FPGA-proven | [ZipCPU/wb2axip](https://github.com/ZipCPU/wb2axip) | Apache-2.0 (permissive) |
| IP | TileLink (Rocket Chip) | Coherent TileLink fabric in the Rocket Chip generator | Silicon-proven | [chipsalliance/rocket-chip](https://github.com/chipsalliance/rocket-chip) | BSD-3-Clause and Apache-2.0 (mixed) |
| IP | CoupledL2 | Coherent L2 cache with TileLink and CHI interfaces | Mature | [OpenXiangShan/CoupledL2](https://github.com/OpenXiangShan/CoupledL2) | MulanPSL-2.0 (permissive) |

## Caches and coherence

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | OpenPiton P-Mesh caches | Directory-coherent cache hierarchy and NoC | Silicon-proven | [PrincetonUniversity/openpiton](https://github.com/PrincetonUniversity/openpiton) | GPL-2.0 (OpenSPARC parts), BSD-3-Clause (Princeton parts) (mixed) |
| IP | HuanCun | Non-inclusive shared L3 cache for XiangShan | Silicon-proven | [OpenXiangShan/HuanCun](https://github.com/OpenXiangShan/HuanCun) | MulanPSL-2.0 (permissive) |
| IP | AXI LLC | Last-level cache with AXI ports and scratchpad mode | Silicon-proven | [pulp-platform/axi_llc](https://github.com/pulp-platform/axi_llc) | SHL-0.51 (permissive) |
| IP | SiFive inclusive cache | Shared inclusive L2 for Rocket Chip | Silicon-proven | [chipsalliance/rocket-chip-inclusive-cache](https://github.com/chipsalliance/rocket-chip-inclusive-cache) | Apache-2.0 (permissive) |
| IP | CV-HPDcache | High-performance non-blocking L1 data cache | Mature | [openhwfoundation/cv-hpdcache](https://github.com/openhwfoundation/cv-hpdcache) | SHL-2.1 (permissive) |

## DRAM and flash controllers

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | OpenHBM | HBM4 controller, PHY shim, test and RAS RTL; does not include a real PHY | Early stage | [Netie-AI/OpenHBM](https://github.com/Netie-AI/OpenHBM) | Apache-2.0 RTL, CERN-OHL-W-2.0 analog (mixed) |
| IP | LiteDRAM | SDR, DDR to DDR4 and LPDDR controller with FPGA PHYs | FPGA-proven | [enjoy-digital/litedram](https://github.com/enjoy-digital/litedram) | BSD-2-Clause (permissive) |
| IP | UberDDR3 | DDR3 controller with formal checks and ECC | FPGA-proven | [AngeloJacobo/UberDDR3](https://github.com/AngeloJacobo/UberDDR3) | GPL-3.0 (strong copyleft) |
| IP | HyperBus | HyperRAM and HyperFlash controller with ASIC PHY | Silicon-proven | [pulp-platform/hyperbus](https://github.com/pulp-platform/hyperbus) | SHL-0.51 (permissive) |
| IP | sdspi | SD, SDIO and eMMC controllers | FPGA-proven | [ZipCPU/sdspi](https://github.com/ZipCPU/sdspi) | GPL-3.0 (strong copyleft) |
| IP | DDR5 PHY (student project) | Digital part of a DDR5 PHY | Educational (last push 2024-03) | [Shehab-Naga/ddr5_phy](https://github.com/Shehab-Naga/ddr5_phy) | MIT (permissive) |
| IP | Wavious LPDDR PHY | LPDDR4x and LPDDR5 PHY RTL published by Wavious; the analog macros still have to be supplied per process | Early stage (last push 2021-07) | [waviousllc/wav-lpddr-hw](https://github.com/waviousllc/wav-lpddr-hw) | Apache-2.0 (permissive) |
| IP | OpenSSD | NVMe SSD controller platform with NAND flash controller | Mature (last push 2022-07) | [Cosmos-OpenSSD/Cosmos-plus-OpenSSD](https://github.com/Cosmos-OpenSSD/Cosmos-plus-OpenSSD) | GPL-3.0 (strong copyleft) |

## PCIe, CXL and host interfaces

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | LitePCIe | PCIe endpoint core and DMA over FPGA hard PHY or hard IP | FPGA-proven | [enjoy-digital/litepcie](https://github.com/enjoy-digital/litepcie) | BSD-2-Clause (permissive) |
| IP | LUNA | USB 2 and USB 3 gateware framework in Amaranth | FPGA-proven | [greatscottgadgets/luna](https://github.com/greatscottgadgets/luna) | BSD-3-Clause (permissive) |
| IP | usb3_pipe | USB3 SuperSpeed PIPE over FPGA transceivers | Research | [enjoy-digital/usb3_pipe](https://github.com/enjoy-digital/usb3_pipe) | BSD-2-Clause (permissive) |
| IP | verilog-pcie | PCIe DMA and TLP components; superseded by taxi | FPGA-proven (last push 2024-04) | [alexforencich/verilog-pcie](https://github.com/alexforencich/verilog-pcie) | MIT (permissive) |
| IP | OpenCAPI OMI host | Open Memory Interface host reference design | FPGA-proven (last push 2023-01) | [OpenCAPI/omi_host_fire](https://github.com/OpenCAPI/omi_host_fire) | Apache-2.0 (permissive) |
| IP | ValentyUSB | USB full-speed device core | FPGA-proven (last push 2022-06) | [im-tomu/valentyusb](https://github.com/im-tomu/valentyusb) | BSD-3-Clause (permissive) |

## Ethernet, networking and fabric

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | Vibe-UALink | UALink 2.0 protocol stack and switch RTL with a pyuvm environment; no SerDes, not certified | Early stage | [Jiajun-Huang/Vibe-UALink](https://github.com/Jiajun-Huang/Vibe-UALink) | None stated |
| IP | verilog-ethernet | 1G, 10G and 25G MAC, PHY and UDP/IP stack; superseded by taxi | FPGA-proven | [alexforencich/verilog-ethernet](https://github.com/alexforencich/verilog-ethernet) | MIT (permissive) |
| IP | LiteEth | Small Ethernet MAC and UDP core | FPGA-proven | [enjoy-digital/liteeth](https://github.com/enjoy-digital/liteeth) | BSD-2-Clause (permissive) |
| IP | FPGA RDMA stack | TCP/IP and RoCEv2 RDMA for 10G and 100G | FPGA-proven | [fpgasystems/fpga-network-stack](https://github.com/fpgasystems/fpga-network-stack) | BSD-3-Clause (permissive) |
| IP | Coyote | FPGA shell with RDMA, virtual memory and multi-tenancy | FPGA-proven | [fpgasystems/Coyote](https://github.com/fpgasystems/Coyote) | MIT (permissive) |
| IP | blue-rdma | RoCEv2 RDMA NIC in Bluespec | In development | [datenlord/blue-rdma](https://github.com/datenlord/blue-rdma) | GPL-2.0 (strong copyleft) |
| IP | openwifi | Full-stack 802.11 a/g/n SDR with Linux driver | FPGA-proven | [open-sdr/openwifi](https://github.com/open-sdr/openwifi) | AGPL-3.0 (strong copyleft) |
| IP | White Rabbit | Sub-nanosecond time synchronization over Ethernet, from CERN | Production | [gitlab.com/ohwr/project/wr-cores](https://gitlab.com/ohwr/project/wr-cores) | CERN-OHL / LGPL (mixed) (mixed) |
| IP | Corundum | Open 10G to 100G NIC with driver | FPGA-proven (last push 2024-07) | [corundum/corundum](https://github.com/corundum/corundum) | BSD-2-Clause (permissive) |
| IP | OpenNIC | AMD FPGA NIC shell using the hard 100G MAC | FPGA-proven (last push 2022-12) | [Xilinx/open-nic](https://github.com/Xilinx/open-nic) | Apache-2.0 (permissive) |
| IP | Corundum Ethernet switch | Ethernet switch RTL | Research (last push 2023-06) | [corundum/ethernet-switch](https://github.com/corundum/ethernet-switch) | None stated (ask the author) (no license) |
| IP | NetFPGA PLUS | Research platform for 100G switches and NICs | FPGA-proven (last push 2024-07) | [NetFPGA/NetFPGA-PLUS](https://github.com/NetFPGA/NetFPGA-PLUS) | Apache-2.0 (permissive) |

## Chiplet and die-to-die

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | Open Chiplet Atlas harness | Reference chiplet harness for the Open Chiplet Architecture | In development | [tenstorrent/tt-oca-harness](https://github.com/tenstorrent/tt-oca-harness) | Apache-2.0 (permissive) |
| IP | AXI over UCIe | RTL bridge carrying AXI over UCIe from Tenstorrent | In development | [tenstorrent/tt-oca-harness-aou](https://github.com/tenstorrent/tt-oca-harness-aou) | Apache-2.0 (permissive) |
| IP | Berkeley UCIe | Chisel UCIe digital implementation | In development | [ucb-bar/ucie](https://github.com/ucb-bar/ucie) | BSD-3-Clause (permissive) |
| IP | PULP Serial Link | Simple source-synchronous die-to-die AXI link | Silicon-proven | [pulp-platform/serial_link](https://github.com/pulp-platform/serial_link) | SHL-0.51 (permissive) |
| IP | AIB PHY hardware | Open AIB PHY design files | Silicon-proven (last push 2024-09) | [chipsalliance/aib-phy-hardware](https://github.com/chipsalliance/aib-phy-hardware) | Apache-2.0 (permissive) |
| Spec | AIB specification | Advanced Interface Bus die-to-die specification from Intel | Mature (last push 2022-08) | [chipsalliance/AIB-specification](https://github.com/chipsalliance/AIB-specification) | OWFa 1.0 (specification) |

## Low-speed peripherals

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | OpenTitan peripherals | UART, SPI host and device, I2C, GPIO, USB device, timers and PWM with full DV | Production | [lowRISC/opentitan](https://github.com/lowRISC/opentitan) | Apache-2.0 (permissive) |
| IP | PULP register interface | Simple register bus with converters | Silicon-proven | [pulp-platform/register_interface](https://github.com/pulp-platform/register_interface) | SHL-0.51 (permissive) |
| IP | PULP iDMA | Modular DMA engine | Silicon-proven | [pulp-platform/iDMA](https://github.com/pulp-platform/iDMA) | SHL-0.51 (permissive) |
| IP | OpenCores I2C and peripherals | Long-running archive of open cores; quality varies | Mature | [opencores.org/projects](https://opencores.org/projects) | Mixed (per project) (mixed) |
| IP | CTU CAN FD | CAN FD controller with Linux driver; current versions forbid commercial use, older 2015-2020 code was MIT | FPGA-proven | [SELOSYS/CTU-CAN-FD](https://github.com/SELOSYS/CTU-CAN-FD) | Non-commercial (custom); 2015-2020 code MIT (non-commercial) |
| IP | hdmi | HDMI video and audio transmitter | FPGA-proven | [hdl-util/hdmi](https://github.com/hdl-util/hdmi) | Apache-2.0 or MIT (permissive) |
| IP | Analog Devices HDL | JESD204, data converter and DMA cores with reference designs | Production | [analogdevicesinc/hdl](https://github.com/analogdevicesinc/hdl) | Mixed per module (BSD, LGPL, GPL) (mixed) |

## Common cells, arithmetic and signal processing

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | PULP common_cells | FIFOs, arbiters, CDCs and counters | Silicon-proven | [pulp-platform/common_cells](https://github.com/pulp-platform/common_cells) | SHL-0.51 (permissive) |
| IP | OpenTitan prim library | Hardened primitives, CDC, ECC and memory wrappers in hw/ip/prim | Production | [lowRISC/opentitan](https://github.com/lowRISC/opentitan) | Apache-2.0 (permissive) |
| IP | BaseJump STL | Large SystemVerilog standard library | Silicon-proven | [bespoke-silicon-group/basejump_stl](https://github.com/bespoke-silicon-group/basejump_stl) | SHL-0.51 (permissive) |
| IP | CVFPU (FPnew) | Parametric multi-format floating-point unit | Silicon-proven | [openhwfoundation/cvfpu](https://github.com/openhwfoundation/cvfpu) | Apache-2.0 (permissive) |
| IP | Berkeley HardFloat | Chisel floating-point units | Silicon-proven | [ucb-bar/berkeley-hardfloat](https://github.com/ucb-bar/berkeley-hardfloat) | BSD-3-Clause (permissive) |
| IP | hdl-modules | Reviewed VHDL building blocks including AXI and CDC | FPGA-proven | [hdl-modules/hdl-modules](https://github.com/hdl-modules/hdl-modules) | BSD-3-Clause (permissive) |
| IP | PoC library | Pile of Cores VHDL library | Mature | [VHDL/PoC](https://github.com/VHDL/PoC) | Apache-2.0 (permissive) |
| IP | OH! | Verilog library for ASIC and FPGA, from the Epiphany chips | Silicon-proven (archived) | [aolofsson/oh](https://github.com/aolofsson/oh) | MIT (permissive) |
| IP | SURF | SLAC VHDL library for FPGA and ASIC, including Ethernet, JESD and PGP | Production | [slaclab/surf](https://github.com/slaclab/surf) | BSD-3-Clause (permissive) |
| IP | FloPoCo | Generator of custom arithmetic cores | Mature | [gitlab.com/flopoco/flopoco](https://gitlab.com/flopoco/flopoco) | AGPL (see repo) (strong copyleft) |
| IP | FEC codec library | BCH, Reed-Solomon, LDPC and Turbo codecs | Mature | [dshekhalev/FEC](https://github.com/dshekhalev/FEC) | MIT (permissive) |
| IP | basic_verilog | Utility modules and scripts for FPGA projects | Mature | [pConst/basic_verilog](https://github.com/pConst/basic_verilog) | CC-BY-SA-4.0 (strong copyleft) |
| IP | dspfilters | FIR filter collection with formal proofs | FPGA-proven (last push 2024-01) | [ZipCPU/dspfilters](https://github.com/ZipCPU/dspfilters) | LGPL-3.0 (weak copyleft) |

## Debug, trace and test access

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | RISC-V Debug Module | Debug module and JTAG transport compliant with spec 0.13 | Silicon-proven | [pulp-platform/riscv-dbg](https://github.com/pulp-platform/riscv-dbg) | SHL-0.51 (permissive) |
| Tool | OpenOCD | On-chip debugger and JTAG host software | Production | [openocd-org/openocd](https://github.com/openocd-org/openocd) | GPL-2.0-or-later (strong copyleft) |
| Tool | LiteScope | Embedded logic analyzer for LiteX | FPGA-proven | [enjoy-digital/litescope](https://github.com/enjoy-digital/litescope) | BSD-2-Clause (permissive) |
| Tool | Manta | In-situ FPGA debug tool | FPGA-proven | [fischermoseley/manta](https://github.com/fischermoseley/manta) | GPL-3.0 (strong copyleft) |
