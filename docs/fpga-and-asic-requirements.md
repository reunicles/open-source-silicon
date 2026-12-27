# What an FPGA or ASIC needs, and where to get it from open source

[Back to index](../README.md)

An FPGA design ends in a bitstream for a chip that already exists. An ASIC design ends in mask data for a new chip, so it also needs a process design kit, cell libraries, memories, I/O, analog blocks, physical signoff, test, packaging and a foundry slot.

## Tools, step by step

| Step | FPGA | ASIC | Open source choice | What is missing |
|---|---|---|---|---|
| Specification and registers | Yes | Yes | SystemRDL with PeakRDL, RgGen, WaveDrom, Sail for RISC-V | No open requirements-to-signoff traceability tool at commercial level |
| Architecture modeling | Useful | Yes | gem5, Timeloop with Accelergy, SCALE-Sim, Ramulator 2, ASTRA-sim | Models need calibration against real silicon |
| RTL design | Yes | Yes | SystemVerilog with slang and Verible, Chisel, SpinalHDL, Amaranth | |
| High-level synthesis | Optional | Optional | XLS, Bambu, Dynamatic, Allo | Less automated than Vitis HLS or Catapult |
| Simulation | Yes | Yes | Verilator, Icarus Verilog, GHDL, NVC | Full UVM support and mixed-language runs |
| Testbenches | Yes | Yes | cocotb, pyuvm, UVM library, UVVM, OSVVM | Commercial-grade protocol VIP |
| Formal and equivalence | Useful | Yes | SymbiYosys, EQY, Kepler Formal, EBMC | Large-design equivalence checking |
| Clock and reset crossing checks | Yes | Yes | Verible and slang catch some coding errors | No mature open CDC or RDC signoff tool |
| Synthesis | Yes | Yes | Yosys with ABC | Quality of results trails commercial synthesis on large designs |
| Place and route | Yes | Yes | nextpnr or VTR for FPGA, OpenROAD or LibreLane for ASIC | Vendor tools for recent FPGA families; advanced-node rules for ASIC |
| Static timing | In nextpnr | OpenSTA | OpenSTA | Foundry-qualified signoff |
| Parasitic extraction | No | Yes | OpenRCX, Magic, KPEX | Qualified accuracy at advanced nodes |
| Power and IR drop | Vendor estimator | Yes | OpenSTA power, OpenROAD PDNSim | Dynamic IR and electromigration signoff |
| DRC and LVS | No | Yes | KLayout, Magic, Netgen, CVC | Foundry decks below 55 nm |
| Design for test | No | Yes | Fault, OpenROAD scan insertion | Compression, memory BIST and diagnosis |
| Analog design | No | Usually | Xschem, ngspice, Xyce, KLayout, Magic, OpenVAF | Mature automated layout and signoff |
| Programming or fabrication | openFPGALoader | Foundry shuttle | See [Shuttles](../catalog/15-shuttles-communities.md) | Open access below 55 nm |
| Package and thermal | No | Yes | IHP Open ADK, HotSpot, 3D-ICE, Elmer, openEMS | Integrated substrate and interposer signoff |
| Board | Yes | Yes | KiCad | |
| Firmware, drivers and compilers | Yes | Yes | LLVM, GCC, OpenSBI, U-Boot, Linux, Zephyr | |

## IP blocks for a typical SoC

| Block | FPGA | ASIC | Open source choice | What is missing |
|---|---|---|---|---|
| Control CPU | Yes | Yes | Ibex, VeeR EL2, CV32E40P, Hazard3, VexRiscv | |
| Linux-class CPU | Optional | Optional | CVA6, Rocket, XiangShan, OpenC910 | |
| AI or GPU engine | Optional | Optional | Gemmini, NVDLA, Vortex, openTPU | Performance and software far from commercial parts |
| Interconnect | Yes | Yes | PULP AXI, FlooNoC, taxi, TileLink | |
| Root of trust | Optional | Usually | Caliptra, OpenTitan | |
| Low-speed I/O | Yes | Yes | OpenTitan UART, SPI and I2C; CHIPS Alliance I3C | |
| DRAM controller | Yes | Yes | LiteDRAM, UberDDR3 | DDR5, LPDDR5X and HBM |
| DRAM PHY | Hard block in the FPGA | Yes | Wavious LPDDR RTL as a reference | Licensed PHY needed |
| PCIe and CXL | Hard block plus LitePCIe or taxi | Yes | Controllers only partly covered | Full endpoint or root controller and the PHY |
| Ethernet | Hard transceiver plus taxi or LiteEth | Yes | MAC and PCS up to 25G in taxi and verilog-ethernet | SerDes |
| Die-to-die | No | Chiplets only | Berkeley UCIe, PULP Serial Link, AIB | Production UCIe PHY |
| SRAM | Block RAM in the FPGA | Yes | OpenRAM, SRAM22, DFFRAM | Dense compilers at advanced nodes |
| Standard cells and I/O | No | Yes | SKY130, GF180MCU and IHP libraries | Cells below 55 nm |
| PLL and clocks | Built into the FPGA | Yes | Shuttle-grade designs only | Characterized low-jitter PLL |
| Regulators, bandgap, sensors, ADC | No | Usually | OpenFASOC, Chipalooza, IHP AnalogAcademy | Production characterization |
| Debug | Yes | Yes | PULP riscv-dbg, OpenOCD, LiteScope | |

## Recommended starting stacks

**FPGA.** Use the [OSS CAD Suite](https://github.com/YosysHQ/oss-cad-suite-build) with an iCE40 or ECP5 board. It bundles Yosys, nextpnr, simulators and formal tools. Add [LiteX](https://github.com/enjoy-digital/litex) for a complete SoC and [cocotb](https://github.com/cocotb/cocotb) for tests. For AMD UltraScale+ or AWS F2, use open RTL and simulation with Vivado for implementation.

**Digital ASIC.** Use [LibreLane](https://github.com/librelane/librelane) with SKY130, GF180MCU or IHP SG13G2. [Croc](https://github.com/pulp-platform/croc) is a complete small SoC with an open flow to copy from. [Tiny Tapeout](https://tinytapeout.com/) is the easiest first tapeout.

**Analog or mixed-signal ASIC.** Use the [IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) container, which has Xschem, ngspice, KLayout, Magic, Netgen and the open PDKs installed, with [IHP AnalogAcademy](https://github.com/IHP-GmbH/IHP-AnalogAcademy) as a course.

**Advanced-node ASIC or chiplet.** Use open source for architecture models, RTL, verification, security IP and software. Budget for commercial signoff tools, a foundry PDK under NDA, and licensed SerDes, DDR, HBM and UCIe PHYs. ASAP7 lets you try an OpenROAD flow on a predictive 7 nm process, but it cannot be manufactured. [OpenPDK](https://github.com/ted-team/openpdk) offers synthetic kits down to 28 nm for practicing with commercial tools, and those cannot be manufactured either.

## Getting a chip made on an open PDK

Prices and dates below were read from the providers' sites on 2026-12-26 and will change.

| Service | Process | What you get | Price | Next dates |
|---|---|---|---|---|
| [Tiny Tapeout](https://tinytapeout.com/) | The IHP27a shuttle was open | One or more small tiles on a shared chip | Depends on size; see its calculator | See site |
| [wafer.space](https://wafer.space/) | GF180MCU | 1,000 dies, from 1.94 × 2.53 mm up to 3.93 × 5.12 mm | $3,000 to $8,000 standard | Run 3 closed on 16 December 2026, parts due Q2 2027 |
| [ChipFoundry chipIgnite](https://chipfoundry.io/) | SkyWater | Up to 15 mm² with a standard I/O ring | $14,950 | CI2705: commit by 20 March 2027, tapeout 19 May 2027 |
| [IHP free MPW](https://ihp-open-designlib.readthedocs.io/en/latest/) | SG13G2 | Free area for selected open source, non-commercial designs, ideally under 2 mm² | Free if selected | No upcoming date was listed |
| [Europractice](https://europractice-ic.com/schedules-prices-2026/) | SG13G2 and many others | Commercial and academic MPW runs | SG13G2 from €5,110 per mm² discounted | See schedule |

Read the PDK terms too. ICsprout 55 nm, for example, allows small test tapeouts but prohibits commercial mass production.
