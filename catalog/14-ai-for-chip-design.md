# AI agents, models and datasets for chip design

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Agents and copilots

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | auto-arch-tournament loop | Agents propose, prove and benchmark CPU microarchitecture changes | Research | [FeSens/auto-arch-tournament](https://github.com/FeSens/auto-arch-tournament) | Apache-2.0 (permissive) |
| Tool | MAGE | Multi-agent RTL generation | Research | [stable-lab/MAGE](https://github.com/stable-lab/MAGE) | MIT (permissive) |
| Tool | ORAssistant | Retrieval-based assistant for OpenROAD | In development | [The-OpenROAD-Project/ORAssistant](https://github.com/The-OpenROAD-Project/ORAssistant) | GPL-3.0 (strong copyleft) |
| Tool | TraceWeave | MCP server for RTL simulation debug | Early stage | [gokeshenzhen/TraceWeave](https://github.com/gokeshenzhen/TraceWeave) | MIT (permissive) |
| Tool | Virtuoso Bridge Lite | Lets agents drive Cadence Virtuoso and Spectre; needs those licenses | In development | [Arcadia-1/virtuoso-bridge-lite](https://github.com/Arcadia-1/virtuoso-bridge-lite) | MIT (permissive) |
| Tool | KiCad MCP Server | Lets language models drive KiCad | In development | [mixelpixx/KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | MIT (permissive) |
| Tool | Agentic-EDA | Place-and-route code written from scratch by an LLM agent, with its engineering guide, an ISPD 2026 timing optimizer and 14 routed layouts | Research | [lamda-bbo/Agentic-EDA](https://github.com/lamda-bbo/Agentic-EDA) | MIT (permissive) |
| Tool | AuDoPEDA | OpenROAD source changes written by coding agents, with the diffs and evaluation | Research | [ABKGroup/AuDoPEDA](https://github.com/ABKGroup/AuDoPEDA) | BSD-3-Clause (permissive) |
| Tool | ORFS-Agent | LLM agent that tunes OpenROAD-flow-scripts parameters | Research | [ABKGroup/ORFS-Agent](https://github.com/ABKGroup/ORFS-Agent) | BSD-3-Clause (permissive) |
| Tool | AgenticPD | Multi-agent search over OpenROAD-flow-scripts parameters to improve timing | Research | [shuoren-mike/AgenticPD](https://github.com/shuoren-mike/AgenticPD) | BSD-3-Clause (permissive) |
| Tool | EvoPlace | LLM-evolved global placement algorithms built on DREAMPlace | Research | [yaoxufeng/EvoPlace](https://github.com/yaoxufeng/EvoPlace) | None stated (ask the author) (no license) |
| Tool | MCP4EDA | MCP server that lets assistants run synthesis, simulation and ASIC flows | Research | [NellyW8/MCP4EDA](https://github.com/NellyW8/MCP4EDA) | ISC, per package.json (permissive) |
| Tool | ChatEDA | LLM agent for scripting EDA flows, with instruction data and a 50-task benchmark | Research | [wuhy68/ChatEDA](https://github.com/wuhy68/ChatEDA) | Apache-2.0 (permissive) |
| Tool | Nex-IC | Open model for driving circuit simulators and EDA tools | Early stage | [sii-nex/Nex-IC](https://github.com/sii-nex/Nex-IC) | MIT (permissive) |

## Benchmarks and datasets

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | VerilogEval | Verilog generation benchmark | Mature | [NVlabs/verilog-eval](https://github.com/NVlabs/verilog-eval) | MIT (permissive) |
| Tool | CVDP | NVIDIA benchmark of design and verification problems for models and agents | In development | [NVlabs/cvdp_benchmark](https://github.com/NVlabs/cvdp_benchmark) | Apache-2.0 (permissive) |
| Tool | RTLLM | RTL generation benchmark | Mature | [hkust-zhiyao/RTLLM](https://github.com/hkust-zhiyao/RTLLM) | MIT (permissive) |
| Tool | CircuitNet | Physical design dataset for congestion, IR drop and timing | Mature | [circuitnet/CircuitNet](https://github.com/circuitnet/CircuitNet) | BSD-3-Clause (permissive) |
| Tool | EDA Corpus | Question and script dataset for OpenROAD | In development | [OpenROAD-Assistant/EDA-Corpus](https://github.com/OpenROAD-Assistant/EDA-Corpus) | CC-BY-4.0 (permissive) |
| Tool | AnalogLayoutWorld | Benchmark for agentic analog layout | Research | [Nova-Silicon/AnalogLayoutWorld](https://github.com/Nova-Silicon/AnalogLayoutWorld) | Apache-2.0 (permissive) |
| Tool | AnalogGym | Analog sizing benchmark on open PDKs | Research | [CODA-Team/AnalogGym](https://github.com/CODA-Team/AnalogGym) | BSD-3-Clause (permissive) |
| Tool | ISPD 2026 contest | Benchmarks, ASAP7 platform and evaluator for post-placement buffering and sizing | Research | [ABKGroup/ISPD26-Contest](https://github.com/ABKGroup/ISPD26-Contest) | BSD-3-Clause (permissive) |
