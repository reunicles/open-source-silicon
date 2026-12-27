# Security IP and roots of trust

[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)

## Roots of trust

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Spec | Caliptra | Datacenter SoC root of trust specification and documentation from AMD, Google, Microsoft and NVIDIA | Production | [chipsalliance/Caliptra](https://github.com/chipsalliance/Caliptra) | Apache-2.0 (permissive) |
| IP | Caliptra RTL | RTL of the Caliptra core | Production | [chipsalliance/caliptra-rtl](https://github.com/chipsalliance/caliptra-rtl) | Apache-2.0 (permissive) |
| IP | Caliptra Subsystem | Caliptra 2.x subsystem with manufacturer control unit | Mature | [chipsalliance/caliptra-ss](https://github.com/chipsalliance/caliptra-ss) | Apache-2.0 (permissive) |
| Tool | Caliptra firmware | ROM, FMC, runtime firmware and drivers | Production | [chipsalliance/caliptra-sw](https://github.com/chipsalliance/caliptra-sw) | Apache-2.0 (permissive) |
| IP | Adams Bridge | Post-quantum ML-DSA and ML-KEM accelerator used by Caliptra | Mature | [chipsalliance/adams-bridge](https://github.com/chipsalliance/adams-bridge) | Apache-2.0 (permissive) |
| IP | I3C core | I3C controller and target with recovery interface, used in Caliptra | In development | [chipsalliance/i3c-core](https://github.com/chipsalliance/i3c-core) | Apache-2.0 (permissive) |
| IP | OpenTitan | Discrete and integrated silicon root of trust, shipping in Chromebooks | Production | [lowRISC/opentitan](https://github.com/lowRISC/opentitan) | Apache-2.0 (permissive) |
| Tool | OpenPRoT | Open platform root of trust firmware stack | In development | [OpenPRoT/openprot](https://github.com/OpenPRoT/openprot) | Apache-2.0 (permissive) |
| IP | Keystone | RISC-V trusted execution environment | Research (archived) | [keystone-enclave/keystone](https://github.com/keystone-enclave/keystone) | BSD-3-Clause (permissive) |

## Cryptographic cores

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| IP | secworks AES | AES-128 and AES-256 core | Silicon-proven | [secworks/aes](https://github.com/secworks/aes) | BSD-2-Clause (permissive) |
| IP | secworks SHA-256 | SHA-256 core | Silicon-proven | [secworks/sha256](https://github.com/secworks/sha256) | BSD-2-Clause (permissive) |
| IP | secworks ChaCha | ChaCha stream cipher | FPGA-proven | [secworks/chacha](https://github.com/secworks/chacha) | BSD-2-Clause (permissive) |
| IP | neoTRNG | Platform-independent true random number generator | FPGA-proven | [stnolting/neoTRNG](https://github.com/stnolting/neoTRNG) | BSD-3-Clause (permissive) |
| IP | OpenTitan crypto | Masked AES, HMAC, KMAC, OTBN big-number engine, CSRNG and entropy source | Production | [lowRISC/opentitan](https://github.com/lowRISC/opentitan) | Apache-2.0 (permissive) |
| IP | XCrypto | RISC-V cryptographic extension research | Research (archived) | [scarv/xcrypto](https://github.com/scarv/xcrypto) | MIT (permissive) |
| IP | CHERIoT Ibex | Ibex with CHERI memory safety for embedded devices | In development | [microsoft/cheriot-ibex](https://github.com/microsoft/cheriot-ibex) | Apache-2.0 (permissive) |

## Security analysis tools

| IP/Tool | Name | Description | Maturity | Link | LicenseType |
|---|---|---|---|---|---|
| Tool | PROLEAD | Probing-based leakage detection for masked hardware | Research | [ChairImpSec/PROLEAD](https://github.com/ChairImpSec/PROLEAD) | BSD-3-Clause (permissive) |
| Tool | SILVER | Formal verification of masked circuits | Research | [Chair-for-Security-Engineering/SILVER](https://github.com/Chair-for-Security-Engineering/SILVER) | Non-commercial (custom) (non-commercial) |
| Tool | ChipWhisperer | Side-channel and fault injection platform | Production | [newaetech/chipwhisperer](https://github.com/newaetech/chipwhisperer) | Apache-2.0 (permissive) |
| Tool | CWE hardware weaknesses | Hardware design weakness taxonomy | Production | [cwe.mitre.org/data/definitions/1194.html](https://cwe.mitre.org/data/definitions/1194.html) | Free to use (MITRE terms) |
