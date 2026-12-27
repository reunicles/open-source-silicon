# Package, chiplet assembly, thermal and signal integrity

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Chiplet and 3D design tools

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | OpenROAD 3DIC (3DBlox) | 3D database and 3DBlox reader for multi-die assemblies | In development | [The-OpenROAD-Project/OpenROAD](https://github.com/The-OpenROAD-Project/OpenROAD) | BSD-3-Clause (permissive) |
| Spec | 3Dblox | Language describing 3D stacks and die-to-die connections, being standardized as IEEE P3537 | In development | [sagroups.ieee.org/3537](https://sagroups.ieee.org/3537/) | Specification (IEEE working group) |
| Spec | Chiplet Data Extensible Markup Language (CDXML) | Machine-readable chiplet descriptions from the Open Compute Project | In development | [opencompute.org/projects/server/open-chiplet-economy](https://www.opencompute.org/projects/server/open-chiplet-economy/) | Specification (OCP terms) |
| IP | IHP Open ADK | Assembly design kit for heterogeneous chiplet integration | Early stage | [IHP-GmbH/IHP-Open-ADK](https://github.com/IHP-GmbH/IHP-Open-ADK) | Apache-2.0 (permissive) |
| IP | IHP interposer PDK (OpenIntM4TM2) | Open PDK for a passive interposer in the IHP metal stack | Early stage | [IHP-GmbH/OpenIntM4TM2](https://github.com/IHP-GmbH/OpenIntM4TM2) | Apache-2.0 (permissive) |
| IP | IHP interconnect PDK | Interconnect definitions for the IHP interposer | Early stage | [IHP-GmbH/IHP-Interconnect-IntM4TM2](https://github.com/IHP-GmbH/IHP-Interconnect-IntM4TM2) | Apache-2.0 (permissive) |
| Tool | IHP chiplet-studio | 3D viewer for chiplet assemblies | Early stage | [IHP-GmbH/chiplet-studio](https://github.com/IHP-GmbH/chiplet-studio) | GPL-3.0 (strong copyleft) |
| Spec | IHP chiplet-spec | Chiplet description format used by the IHP assembly kit | Early stage | [IHP-GmbH/chiplet-system-spec](https://github.com/IHP-GmbH/chiplet-system-spec) | Apache-2.0 (permissive) |
| Tool | gds2kicad | Converts GDS to KiCad for package and interposer work | Early stage | [IHP-GmbH/gds2kicad](https://github.com/IHP-GmbH/gds2kicad) | GPL-3.0 (strong copyleft) |
| Tool | Chiplets KiCad plugin | Exports chiplet assemblies from KiCad | Early stage | [IHP-GmbH/Chiplets-KiCad-Plugin](https://github.com/IHP-GmbH/Chiplets-KiCad-Plugin) | GPL-3.0 (strong copyleft) |
| Tool | Open3DFlow | 3D IC flow using open EDA tools | Research (last push 2024-10) | [Lcrypto/Open3DFlow](https://github.com/Lcrypto/Open3DFlow) | MIT (permissive) |
| Tool | RapidChiplet | Fast exploration of chiplet architectures and die-to-die networks | Research | [spcl/rapidchiplet](https://github.com/spcl/rapidchiplet) | None stated (ask the author) (no license) |
| Tool | Gemini chiplet mapper | Mapping and architecture co-exploration for chiplet DNN accelerators | Research | [SET-Scheduling-Project/GEMINI-HPCA2024](https://github.com/SET-Scheduling-Project/GEMINI-HPCA2024) | None stated (ask the author) (no license) |
| Tool | ChipletPart | Cost-aware partitioning of designs into chiplets | Research | [ABKGroup/ChipletPart](https://github.com/ABKGroup/ChipletPart) | BSD-3-Clause (permissive) |
| Tool | TAP-2.5D | Thermally aware chiplet placement | Research (last push 2021-06) | [bu-icsg/TAP-2.5D](https://github.com/bu-icsg/TAP-2.5D) | Apache-2.0 (permissive) |
| Tool | Chiplet Actuary | Cost model for multi-chiplet systems | Research | [Yinxiao-Feng/chiplet-actuary](https://github.com/Yinxiao-Feng/chiplet-actuary) | MIT (permissive) |
| Tool | muchiSim | Performance, energy and cost simulator for multi-chip manycores | Research (last push 2024-06) | [PrincetonUniversity/muchiSim](https://github.com/PrincetonUniversity/muchiSim) | Academic use only (Clear BSD variant) (non-commercial) |
| Tool | TaiWei | 3D IC physical design platform | Research | [CODA-Team/TaiWei](https://github.com/CODA-Team/TaiWei) | BSD-3-Clause (permissive) |

## Thermal and mechanical analysis

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | HotSpot | Compact thermal model for dies, 3D stacks and packages | Mature (last push 2023-11) | [uvahotspot/HotSpot](https://github.com/uvahotspot/HotSpot) | Custom permissive (UVA) (permissive) |
| Tool | 3D-ICE | Transient thermal simulation of 2D, 2.5D and 3D ICs with liquid cooling | Mature | [esl-epfl/3d-ice](https://github.com/esl-epfl/3d-ice) | GPL-3.0 (strong copyleft) |
| Tool | MFIT | Multi-fidelity thermal modeling for 2.5D and 3D chiplets | Research | [AlishKanani/MFIT](https://github.com/AlishKanani/MFIT) | GPL-3.0 (strong copyleft) |
| Tool | PACT | Parallel compact thermal simulator from standard cell to architecture level | Research | [peaclab/PACT](https://github.com/peaclab/PACT) | GPL-3.0 (strong copyleft) |
| Tool | Elmer FEM | Multiphysics finite-element solver for heat, stress and EM | Production | [ElmerCSC/elmerfem](https://github.com/ElmerCSC/elmerfem) | GPL-2.0 (strong copyleft) |
| Tool | OpenFOAM | CFD for airflow and cold-plate analysis | Production | [OpenFOAM/OpenFOAM-dev](https://github.com/OpenFOAM/OpenFOAM-dev) | GPL-3.0 (strong copyleft) |
| Tool | CalculiX | Structural finite-element solver usable for warpage and solder stress | Production | [Dhondtguido/CalculiX](https://github.com/Dhondtguido/CalculiX) | GPL-2.0 (strong copyleft) |
| Tool | FEniCSx | Python and C++ finite-element framework for custom stress and heat models | Production | [FEniCS/dolfinx](https://github.com/FEniCS/dolfinx) | LGPL-3.0 (weak copyleft) |

## Signal and power integrity

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | SignalIntegrity | S-parameter and channel simulation in Python | Mature | [Nubis-Communications/SignalIntegrity](https://github.com/Nubis-Communications/SignalIntegrity) | GPL-3.0 (strong copyleft) |
| Tool | PyBERT | Serial link simulator with IBIS-AMI support | In development | [capn-freako/PyBERT](https://github.com/capn-freako/PyBERT) | BSD-3-Clause (permissive) |
| Tool | PyIBIS-AMI | IBIS-AMI model development and testing | In development | [capn-freako/PyAMI](https://github.com/capn-freako/PyAMI) | BSD-3-Clause (permissive) |
| Tool | openEMS for packages | 3D EM extraction of package and board structures | Production | [thliebig/openEMS](https://github.com/thliebig/openEMS) | GPL-3.0 (strong copyleft) |
| Tool | scikit-rf channel analysis | Touchstone handling, de-embedding and cascading | Production | [scikit-rf/scikit-rf](https://github.com/scikit-rf/scikit-rf) | BSD-3-Clause (permissive) |
| Tool | gerber2ems | Gerber to openEMS signal integrity simulation | In development | [antmicro/gerber2ems](https://github.com/antmicro/gerber2ems) | Apache-2.0 (permissive) |

## Package layout

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | KiCad for substrates | PCB tool with wire-bond and microvia support, usable for simple substrates | Production | [KiCad/kicad-source-mirror](https://github.com/KiCad/kicad-source-mirror) | GPL-3.0 (strong copyleft) |
| Tool | gdsfactory for interposers | Scripted interposer and test-vehicle layout | Production | [gdsfactory/gdsfactory](https://github.com/gdsfactory/gdsfactory) | Apache-2.0 (permissive) |
| Tool | Tiny Tapeout breakout boards | Carrier and breakout board designs that show working chip mounting | Mature | [TinyTapeout/breakout-pcb](https://github.com/TinyTapeout/breakout-pcb) | Apache-2.0 (permissive) |
| IP | wafer.space chip-on-board PCBs | Wire-bonded chip-on-board PCB designs | In development | [wafer-space/chip-on-board-wire-bonded-pcbs](https://github.com/wafer-space/chip-on-board-wire-bonded-pcbs) | Apache-2.0 (permissive) |
