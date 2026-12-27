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
| [PDKs, standard cells, memories and I/O](catalog/08-pdks-cells-memories.md) | 27 | Manufacturable open PDKs; Predictive and academic PDKs (not manufacturable); Standard cells and I/O; Memory compilers |
| [ASIC implementation: synthesis to GDS and signoff](catalog/09-asic-implementation.md) | 45 | Complete RTL-to-GDS flows; Synthesis and logic optimization; Placement, clock tree and routing; Timing, power and extraction; Physical verification; Design for test; Chip-level harnesses and padframes |
| [FPGA toolchains, fabrics and boards](catalog/10-fpga.md) | 34 | Place, route and bitstream tools; Device databases; Embedded and open FPGA fabrics; Programming, IDEs and project tooling; Datacenter FPGA shells; Open hardware boards and examples |
| [Package, chiplet assembly, thermal and signal integrity](catalog/11-package-chiplet-thermal.md) | 36 | Chiplet and 3D design tools; Thermal and mechanical analysis; Signal and power integrity; Package layout |
| [Boards, server management and lab bring-up](catalog/12-system-board-software.md) | 18 | PCB design; Mechanical and thermal CAD; Server management firmware; Lab, test and measurement |
| [Compilers, drivers, firmware and operating systems for CPUs and GPUs](catalog/13-compilers-drivers-os.md) | 81 | CPU compilers, linkers and C libraries; GPU compilers and shader toolchains; AI and tensor compilers; GPU kernel drivers; GPU runtimes and user-space drivers; Fabric, DMA and device drivers; Boot and platform firmware; Operating systems and embedded Linux builders; Performance and debug tools |
| [AI agents, models and datasets for chip design](catalog/14-ai-for-chip-design.md) | 22 | Agents and copilots; Benchmarks and datasets |
| [Shuttles, organizations and further reading](catalog/15-shuttles-communities.md) | 19 | Ways to get silicon made; Organizations; Curated lists |
<!-- index:end -->

## Where open source is strong and where it is not

| Area | State today |
|---|---|
| RTL design, simulation, lint, formal | Strong. Verilator, Yosys, slang, cocotb and SymbiYosys cover most digital work. Full UVM and mixed-language simulation still favor commercial tools. |
| CPU, interconnect, security IP | Strong. Several RISC-V cores, OpenTitan and Caliptra are in commercial products or silicon. |
| FPGA implementation | Strong for Lattice iCE40 and ECP5, usable for Gowin, GateMate and Xilinx 7-series. UltraScale+, Versal, Agilex and Stratix need vendor tools. |
| ASIC RTL-to-GDS at 130 to 180 nm | Usable end to end with open tools and open PDKs. Expect weaker timing, power and wirelength than commercial tools (see [how big the gap is](#how-big-is-the-gap-to-commercial-place-and-route)). |
| ASIC below 55 nm | OpenROAD supports nodes down to 12 nm, but no manufacturable open PDK exists there, so foundry NDAs and qualified signoff tools are needed. |
| High-speed PHYs | Weak. There is no production-ready open SerDes, DDR5, HBM, PCIe or UCIe PHY. Plan to license these. |
| Signoff extraction, timing and DRC/LVS | Open tools exist, but advanced foundries accept only their qualified tools and decks. |
| Package, thermal, signal integrity | Good solvers, few integrated flows. IHP's assembly kit is the most complete open effort and is early. |
| GPU drivers and compilers | Strong for AMD and Intel. NVIDIA's kernel modules are open, but its GPU firmware and most of the CUDA stack are not. |

## How big is the gap to commercial place and route?

A December 2026 preprint from Nanjing University and Huawei, [LLM Agents Can Beat Commercial EDA Tool from Scratch](https://arxiv.org/abs/2612.35488), ran OpenROAD, an unnamed commercial flow, and tools written by an AI agent on the same seven RISC-V designs. Each design was built on two academic processes that cannot be manufactured.

| Average over seven designs | OpenROAD | Commercial | Agent-written tools |
|---|---|---|---|
| Nangate45: designs that met setup timing | 0 of 7 | 4 of 7 | 6 of 7 |
| Nangate45: power (mW) | 341.6 | 300.1 | 297.3 |
| Nangate45: routed wirelength (mm) | 4,854.8 | 3,160.4 | 3,020.4 |
| ASAP7: designs that met setup timing | 1 of 7 | 6 of 7 | 6 of 7 |
| ASAP7: power (mW) | 88.0 | 81.3 | 80.8 |
| ASAP7: routed wirelength (mm) | 1,115.8 | 872.6 | 795.1 |

What this means for someone choosing tools:

- **OpenROAD trails commercial tools on quality.** In this test it used 8 to 14% more power and 28 to 54% more wire. Leave margin in clock and area targets.
- **Agents can now write useful physical design code.** The authors released [Agentic-EDA](https://github.com/lamda-bbo/Agentic-EDA) under the MIT license. In one side test, the agent did better writing its own tool than working on top of OpenROAD, where slow runs allowed 11 evaluations instead of 42.
- **It does not remove the need for commercial tools.** Commercial software still did the DRC, extraction, timing and power checks that guided the agent.

Treat the agent result as promising, not settled. The paper is a preprint, the agent wrote a separate tool for each design with 8 to 24 hours of work, timing was checked only at the typical corner, and nothing was fabricated. In its 3D stacking test, seven of eight layouts missed timing.

## Sharing designs without a foundry PDK

Foundry PDKs are usually under NDA, so a published analog layout is often unusable without the original kit. [OpenPDK](https://github.com/ted-team/openpdk) ([paper](https://arxiv.org/abs/2612.38515), December 2026) works around this with synthetic kits that anyone can redistribute.

- **What you get:** a teaching kit and six mock CMOS kits from 180 to 28 nm under the MIT license, with parameterized cells, simulation models, DRC and LVS decks, and a 54-cell standard cell library for each.
- **When to use it:** teaching, publishing a reproducible analog circuit, or testing a design flow at 28 nm rules without an NDA.
- **When not to:** the kits do not represent any real foundry process, so results do not predict silicon and the layouts cannot be manufactured.
- **What you still need:** the kits target commercial tools such as Virtuoso, Spectre and Calibre. For a flow with open tools, use SKY130, GF180MCU or IHP SG13G2, or ASAP7 for advanced-node experiments.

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

Anyone can fork this repository or propose a change by pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

This catalog and its script are under the [MIT license](LICENSE). The projects it links to keep their own licenses.
