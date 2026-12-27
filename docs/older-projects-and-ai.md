# Which older projects will newer models improve, and which are already obsolete?

[Back to the catalog](../README.md)

**Short answer:** few older projects are obsolete because of AI today. Most of the ones to avoid were replaced by a newer human-led project or stopped being maintained. The large open source tools are good targets for improvement by agents, and the projects that check designs become more valuable.

The verdicts below are editorial judgment as of December 2026. Evidence is linked where it exists. "Judgment" means no direct test was found.

## Improve with newer models

These have working code, public source and an automatic way to tell whether a change helped. That is what agents need.

| Project | What could improve | Evidence |
|---|---|---|
| OpenROAD | Wirelength, timing and power | [AuDoPEDA](https://github.com/abkgroup/AuDoPEDA) had coding agents change OpenROAD's source. It reports better results in 92 of 100 final comparisons, with a median gain of 3.95%. |
| ABC, ngspice, OpenSTA | Speed | One researcher's agents wrote new Rust versions of tools like these. [Most matched or beat the originals](https://arxiv.org/abs/2612.17479) and ran 2 to 13 times faster. |
| DREAMPlace, GEM | GPU speed | The same paper sped up both from their source. Its best results were 1.3 to 2 times faster. |
| Small RISC-V cores (VexRiscv class) | Performance per MHz and area | [auto-arch-tournament](https://github.com/FeSens/auto-arch-tournament) took its own baseline RV32IM core from 2.23 to 2.91 CoreMark/MHz in under 10 hours. VexRiscv's published figure is 2.30. |
| OpenFASOC, ALIGN, Glayout | Analog layout | Promising, but people still lead. In [BeyondDRC](https://github.com/LiixTT/BeyondDRC), experts won 91.5% of stress comparisons and the best agent won 76.5%. |
| nextpnr, Project X-Ray, Project U-Ray | Quality of results and support for more devices | Judgment. Results can be checked against vendor tools and real boards. |
| OpenRAM, DFFRAM | More process nodes and better density | Judgment. The results still need silicon testing. |

## Keep: more valuable as models improve

An agent can write a design quickly. These projects tell you whether it is right, or supply what an agent cannot generate.

| Group | Examples | Why they keep their value |
|---|---|---|
| Reference models and specifications | RISC-V ISA Manual, Sail RISC-V, Spike, riscv-arch-test | They define correct behavior. OpenAI checked its AI-designed core against Spike. |
| Simulation and formal | Verilator, cocotb, SymbiYosys, riscv-formal, Bitwuzla | Agents need fast, trusted checks to work without supervision. |
| Physical checks and process kits | KLayout, Magic, Netgen, SKY130, GF180MCU, IHP SG13G2 | Process data comes from a foundry and silicon measurements, not from a model. |
| IP with silicon or product history | Caliptra, OpenTitan, Ibex, CVA6, XiangShan | Review, certification and silicon results take years to build up. |
| Compilers, drivers and operating systems | LLVM, GCC, Linux, Mesa, Zephyr | Their value is wide hardware support and compatibility. Agents will probably contribute to them, not replace them. |

## At risk: likely to lose users to generated code

These still work. The question is whether you would start with them on a new project.

| Group | Examples | Why |
|---|---|---|
| Small generic IP without silicon history | Simple UART, SPI, AXI and FIFO blocks, small teaching CPUs | A current model can write one to your interface, with tests. Reuse still wins when the block is already proven. |
| Agent projects built around older models | MAGE, ChatEDA, MCP4EDA | They make up for limits that newer models may not have. Compare them with a plain coding agent and the same tools first. |
| Learning-based tools for one narrow task | AutoCkt, MAGICAL | A general agent with a simulator can attempt the same job. No head-to-head test was found. |
| Research code with no recent updates | CUGR, Dr. CU, TAP-2.5D, Atalanta | The published method is still useful. An agent may find it easier to rewrite the code than to revive it. |

All four rows are judgment.

## Already replaced or retired, for reasons other than AI

| Older project | Use instead | Basis |
|---|---|---|
| OpenLane (classic) | LibreLane | Its README says it is in maintenance mode and points to LibreLane |
| verilog-axi, verilog-ethernet | taxi | Their READMEs say they are deprecated in favor of taxi |
| RePlAce, TritonRoute | OpenROAD | Archived, and now part of OpenROAD |
| chiseltest | ChiselSim | Archived, with no maintainer |
| AMDVLK | Mesa RADV | Its README says it is discontinued. RADV is Mesa's Vulkan driver for the same GPUs. |

An archived project is not always a bad choice. PicoRV32 is archived, but it is small, finished and proven in silicon. NVDLA has had no push since 2022 and is still a useful reference.

## How to test a project yourself

1. Check that it has tests, a reference model or a benchmark that a script can run. Without one, an agent cannot tell whether it is making progress.
2. Give a current model a small, measurable goal, such as 5% less area with every test passing.
3. Compare three results: the original project, the improved version, and a version the model writes from scratch.
4. Check the winner with tests and tools the agent did not see. Agents can overfit to the checks they are given.
5. Send improvements back to the original project if its license and maintainers allow it.
