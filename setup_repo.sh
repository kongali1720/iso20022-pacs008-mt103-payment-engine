#!/usr/bin/env bash
set -e

cat << 'EOF_README' > README.md
<p align="center">
<img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Cybersecurity and Engineering Banner">
</p>

# ISO 20022 `pacs.008` & SWIFT `MT103` Cross-Border Payment Engine

<p align="center">

![ISO 20022](https://img.shields.io/badge/Standard-ISO%2020022%20pacs.008-0A66C2?style=for-the-badge&logo=xml&logoColor=white)
![SWIFT MT103](https://img.shields.io/badge/Legacy%20Rail-SWIFT%20MT103-1E3A8A?style=for-the-badge&logo=academia&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-20%20%2F%2022-339933?style=for-the-badge&logo=node.js&logoColor=white)
![WSL Ubuntu](https://img.shields.io/badge/Environment-WSL%20Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)

</p>

An engineering repository for parsing, validating, and mapping **ISO 20022 `pacs.008` (`FIToFICstmrCdtTrf`)** XML customer credit transfers alongside **SWIFT `MT103`** single customer credit transfer messages. Built for terminal-first workflows in **WSL**, reference integrity checks (`TRN` / `UETR` / `InstrId` / `EndToEndId`), and clear cross-border settlement tracing.

## Processing Flowchart

```text
[Payload pacs.008 / MT103] -> [Syntax Check] -> [Extract Refs & Fields] -> [Validate UETR / TRN / CCY] -> [Map MT103 <-> pacs.008] -> [Audit Log]
flowchart LR
    A[Incoming Message: pacs.008 XML or MT103] --> B[Parse Structure & Tags]
    B --> C[Validate UETR, InstrId, EndToEndId, BIC & CCY]
    C -->|Valid| D[Map MT103 <-> pacs.008]
    C -->|Invalid| E[Log Rejection & Exception]
    D --> F[Write Audit Trace]
☕ Support the Project
If this project has helped your research, learning, or security operations, consider supporting its continued development.

Your support helps sustain development, improve documentation,
maintain existing projects, build new tools, and dedicate more time
to open-source work.

BUILD · SECURE · ANALYZE · INNOV
cat << 'EOF_SEC' > SECURITY.md

Security Policy
Report vulnerabilities privately to the maintainer (kongali1720). Do not commit real PII, live account numbers, IBANs, or production keys into samples/ or source files.
EOF_SEC

cat << 'EOF_LIC' > LICENSE
MIT License

Copyright (c) 2026 Razalee Syahdan (kongali1720)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF_LIC

cat << 'EOF_CIT' > CITATION.cff
cff-version: 1.2.0
title: "ISO 20022 pacs.008 & SWIFT MT103 Cross-Border Payment Engine"
type: software
authors:

family-names: "Syahdan"
given-names: "Razalee"
alias: "kongali1720"
repository-code: "https://github.com/kongali1720/iso20022-pacs008-mt103-payment-engine"
license: MIT
EOF_LIC

cat << 'EOF_COC' > CODE_OF_CONDUCT.md

Code of Conduct
Be respectful, constructive, and focused on technical quality. Report conduct issues directly to kongali1720.
EOF_COC

ls -la
