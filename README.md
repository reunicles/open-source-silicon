# Open source silicon catalog

Open source projects for designing FPGAs and ASICs, from specification to package, board, drivers and compilers. Every category uses the same table: IP/Tool, Name, Description, Maturity, Link, LicenseType.

**New here?** Read [What an FPGA or ASIC needs, and where to get it from open source](docs/fpga-and-asic-requirements.md). It lists each step, the open source choice, and what is still missing.

## Categories

<!-- index:start -->
| Category | Entries | Covers |
|---|---|---|
| [Specification, architecture and system modeling](catalog/01-spec-architecture.md) | 56 | ISA specifications and golden models; Register, memory map and spec-to-RTL tools; Diagrams and documentation; Architecture and performance simulators; AI accelerator modeling; Virtual platforms and SystemC |
| [HDLs, HLS, SoC builders and design entry](catalog/02-hdl-design-entry.md) | 57 | Hardware construction languages; Compiler infrastructure and netlist frameworks; High-level synthesis; SoC builders, IP packaging and build systems; Parsers, linters, formatters and language servers |
| [Simulation, verification and formal](catalog/03-verification.md) | 53 | RTL simulators; Testbench frameworks and methodology; Verification IP; RISC-V processor verification; Formal and equivalence checking; Waveform viewers and debug; Emulation and FPGA-accelerated simulation |
| [Digital IP: CPUs, GPUs and AI accelerators](catalog/04-processors-accelerators.md) | 51 | Application-class RISC-V cores; Embedded RISC-V cores; Other CPUs; Vector, DSP and manycore; GPUs; AI accelerators and NPUs |
| [Digital IP: interconnect, memory, I/O and chiplet links](catalog/05-interconnect-memory-io.md) | 72 | On-chip buses and NoCs; Caches and coherence; DRAM and flash controllers; PCIe, CXL and host interfaces; Ethernet, networking and fabric; Chiplet and die-to-die; Low-speed peripherals; Common cells, arithmetic and signal processing; Debug, trace and test access |
| [Security IP and roots of trust](catalog/06-security.md) | 20 | Roots of trust; Cryptographic cores; Security analysis tools |
| [Analog, mixed-signal and RF](catalog/07-analog-mixed-signal.md) | 43 | Circuit simulators and device models; Schematic, layout and custom design entry; Analog generators, sizing and layout automation; Analog, mixed-signal and RF IP; RF and electromagnetics; Silicon photonics |
| [PDKs, standard cells, memories and I/O](catalog/08-pdks-cells-memories.md) | 26 | Manufacturable open PDKs; Predictive and academic PDKs (not manufacturable); Standard cells and I/O; Memory compilers |
| [ASIC implementation: synthesis to GDS and signoff](catalog/09-asic-implementation.md) | 44 | Complete RTL-to-GDS flows; Synthesis and logic optimization; Placement, clock tree and routing; Timing, power and extraction; Physical verification; Design for test; Chip-level harnesses and padframes |
| [FPGA toolchains, fabrics and boards](catalog/10-fpga.md) | 34 | Place, route and bitstream tools; Device databases; Embedded and open FPGA fabrics; Programming, IDEs and project tooling; Datacenter FPGA shells; Open hardware boards and examples |
| [Package, chiplet assembly, thermal and signal integrity](catalog/11-package-chiplet-thermal.md) | 35 | Chiplet and 3D design tools; Thermal and mechanical analysis; Signal and power integrity; Package layout |
| [Boards, server management and lab bring-up](catalog/12-system-board-software.md) | 18 | PCB design; Mechanical and thermal CAD; Server management firmware; Lab, test and measurement |
| [Compilers, drivers, firmware and operating systems for CPUs and GPUs](catalog/13-compilers-drivers-os.md) | 81 | CPU compilers, linkers and C libraries; GPU compilers and shader toolchains; AI and tensor compilers; GPU kernel drivers; GPU runtimes and user-space drivers; Fabric, DMA and device drivers; Boot and platform firmware; Operating systems and embedded Linux builders; Performance and debug tools |
| [AI agents, models and datasets for chip design](catalog/14-ai-for-chip-design.md) | 13 | Agents and copilots; Benchmarks and datasets |
| [Shuttles, organizations and further reading](catalog/15-shuttles-communities.md) | 18 | Ways to get silicon made; Organizations; Curated lists |
<!-- index:end -->

## Where open source is strong and where it is not

| Area | State today |
|---|---|
| RTL design, simulation, lint, formal | Strong. Verilator, Yosys, slang, cocotb and SymbiYosys cover most digital work. Full UVM and mixed-language simulation still favor commercial tools. |
| CPU, interconnect, security IP | Strong. Several RISC-V cores, OpenTitan and Caliptra are in commercial products or silicon. |
| FPGA implementation | Strong for Lattice iCE40 and ECP5, usable for Gowin, GateMate and Xilinx 7-series. UltraScale+, Versal, Agilex and Stratix need vendor tools. |
| ASIC RTL-to-GDS at 130 to 180 nm | Usable end to end with open tools and open PDKs. |
| ASIC below 55 nm | OpenROAD supports nodes down to 12 nm, but no manufacturable open PDK exists there, so foundry NDAs and qualified signoff tools are needed. |
| High-speed PHYs | Weak. There is no production-ready open SerDes, DDR5, HBM, PCIe or UCIe PHY. Plan to license these. |
| Signoff extraction, timing and DRC/LVS | Open tools exist, but advanced foundries accept only their qualified tools and decks. |
| Package, thermal, signal integrity | Good solvers, few integrated flows. IHP's assembly kit is the most complete open effort and is early. |
| GPU drivers and compilers | Strong for AMD and Intel. NVIDIA's kernel modules are open, but its GPU firmware and most of the CUDA stack are not. |

## How to read the tables

**IP/Tool** is `IP` for something that goes into a chip or board, `Tool` for software used to build, test or run one, and `Spec`, `Service`, `Organization` or `List` where neither fits.

**Maturity** is an editorial judgment, not a certification:

| Level | Meaning |
|---|---|
| Production | Used in commercial products or as an everyday industry tool |
| Silicon-proven | Has been fabricated, or for tools has been used on fabricated chips |
| FPGA-proven | Runs on real FPGA hardware |
| Mature | Stable and widely used, without a silicon claim |
| In development | Useful now, still changing |
| Research | Academic or experimental |
| Early stage | New, incomplete or lightly tested |
| Educational | Made for learning |

`archived` means the owner closed the repository. `last push` appears when nothing has been pushed for two years or more.

**LicenseType** gives the license and its kind: permissive, weak copyleft, strong copyleft, non-commercial, mixed or no license. "None stated" means no license was found, so assume you have no right to reuse the code until the author says otherwise. Copyleft on RTL can reach the whole chip design, so check with counsel before mixing it into a product. Open source licenses also do not grant patents held by standards bodies or third parties (CAN, HDMI and PCIe are examples).

## Checks

GitHub links, last push dates and licenses were checked on 2026-12-27. Where GitHub could not identify a license, the license file or README was read instead. Commit activity and licenses change, so read the project's own license before you depend on it.

## Editing

Add or change rows in [`data/catalog.csv`](data/catalog.csv), then run `python3 scripts/build.py` to regenerate the tables. Don't edit files under `catalog/` by hand.
