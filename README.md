<p align="center">
<img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%">
</p>

<p align="center">
<img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Engineering Banner">
</p>

<h1 align="center">ISO 20022 PACS.008 & MT103 Payment Engine</h1>

<p align="center">
<b>PAYMENT MESSAGE ENGINEERING · ANALYSIS · MAPPING · SIMULATION</b>
</p>

<p align="center">
<img src="https://img.shields.io/badge/ISO-20022-00FF41?style=for-the-badge">
<img src="https://img.shields.io/badge/MESSAGE-PACS.008-00BFFF?style=for-the-badge">
<img src="https://img.shields.io/badge/LEGACY-MT103-FF9900?style=for-the-badge">
<img src="https://img.shields.io/badge/ENGINEERING-RESEARCH-8A2BE2?style=for-the-badge">
<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python">
<img src="https://img.shields.io/badge/PLATFORM-WSL%20%7C%20LINUX-black?style=for-the-badge&logo=linux">
<img src="https://img.shields.io/badge/STATUS-EXPERIMENTAL-yellow?style=for-the-badge">
</p>

<p align="center">
<img src="https://img.shields.io/github/stars/kongali1720/iso20022-pacs008-mt103-payment-engine?style=for-the-badge">
<img src="https://img.shields.io/github/forks/kongali1720/iso20022-pacs008-mt103-payment-engine?style=for-the-badge">
<img src="https://img.shields.io/github/issues/kongali1720/iso20022-pacs008-mt103-payment-engine?style=for-the-badge">
<img src="https://img.shields.io/github/last-commit/kongali1720/iso20022-pacs008-mt103-payment-engine?style=for-the-badge">
</p>

---

# Overview

**ISO 20022 PACS.008 & MT103 Payment Engine** is an engineering research project for analyzing financial messaging structures, exploring legacy-to-modern message mapping concepts, validating synthetic message data, and simulating payment processing workflows.

The project is designed as a terminal-first development environment using Python, XML, structured message parsing, synthetic transaction fixtures, and modular processing components.

## Core Objectives

- Analyze ISO 20022 XML message structures.
- Study legacy MT103 message formats.
- Explore message parsing and field extraction.
- Develop normalized message representations.
- Implement basic validation concepts.
- Simulate transaction-processing lifecycle.
- Generate local audit events.
- Build reproducible synthetic test cases.

---

# Architecture

```mermaid
flowchart TD
    A["Synthetic Input"] --> B["Format Detection"]
    B --> C{"Message Type"}
    C --> D["ISO 20022 XML Parser"]
    C --> E["MT103 Text Parser"]
    D --> F["Field Extraction"]
    E --> F
    F --> G["Normalized Model"]
    G --> H["Validation Layer"]
    H --> I{"Validation"}
    I -->|Pass| J["Simulation Engine"]
    I -->|Fail| K["Validation Report"]
    J --> L["Transaction State"]
    L --> M["Audit Events"]
    M --> N["Simulation Output"]
```

---

# Processing Workflow

```mermaid
flowchart LR
    INPUT["Input"] --> DETECT["Detect"]
    DETECT --> PARSE["Parse"]
    PARSE --> EXTRACT["Extract Fields"]
    EXTRACT --> NORMALIZE["Normalize"]
    NORMALIZE --> VALIDATE["Validate"]
    VALIDATE --> SIMULATE["Simulate"]
    SIMULATE --> AUDIT["Audit"]
    AUDIT --> REPORT["Report"]
```

---

# Transaction Lifecycle

```mermaid
stateDiagram-v2
    [*] --> RECEIVED
    RECEIVED --> PARSED
    PARSED --> VALIDATED
    VALIDATED --> SIMULATED
    VALIDATED --> REJECTED
    SIMULATED --> COMPLETED
    REJECTED --> [*]
    COMPLETED --> [*]
```

---

# Message Research Scope

## ISO 20022

Research areas:

- XML document structure
- Message identification
- Group header
- Transaction identification
- Amount and currency
- Debtor and creditor data
- Agent information
- Remittance information
- Structured payment references

## Legacy MT103

Research areas:

- Message reference
- Bank operation code
- Value date
- Currency and amount
- Ordering customer
- Beneficiary customer
- Remittance information
- Field extraction
- Legacy message parsing

Message mapping is context-dependent. Fields should not be assumed to have direct one-to-one equivalence.

---

# Repository Structure

```text
iso20022-pacs008-mt103-payment-engine/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── docs/
│   ├── architecture/
│   │   └── ARCHITECTURE.md
│   ├── analysis/
│   │   └── MESSAGE-ANALYSIS.md
│   ├── specifications/
│   │   └── MESSAGE-SCOPE.md
│   └── security/
│       └── SECURITY.md
├── examples/
│   ├── pacs008/
│   │   └── sample-pacs008.xml
│   └── mt103/
│       └── sample-mt103.txt
├── src/
│   └── payment_engine/
│       ├── __init__.py
│       └── engine.py
├── tests/
│   └── test_engine.py
└── .github/
    └── workflows/
        └── python-ci.yml
```

---

# Installation

## Clone

```bash
git clone https://github.com/kongali1720/iso20022-pacs008-mt103-payment-engine.git
cd iso20022-pacs008-mt103-payment-engine
```

## Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Install

```bash
pip install -r requirements.txt
```

## Test

```bash
PYTHONPATH=src pytest -v
```

---

# Run the Engine

## ISO 20022 XML

```bash
PYTHONPATH=src python -m payment_engine.engine examples/pacs008/sample-pacs008.xml
```

## MT103

```bash
PYTHONPATH=src python -m payment_engine.engine examples/mt103/sample-mt103.txt
```

---

# Engineering Modules

| Module | Description |
|---|---|
| Format Detection | Identify supported input format |
| XML Parser | Parse XML message structure |
| MT Parser | Extract legacy message fields |
| Field Extraction | Extract candidate values |
| Normalizer | Create normalized internal representation |
| Validator | Run basic consistency checks |
| Simulation Engine | Simulate message lifecycle |
| Audit Layer | Record simulation events |
| Report | Produce structured output |

---

# Security Design

- Synthetic data only.
- No production banking connection.
- No credentials or secrets.
- No payment execution.
- No fund verification.
- No settlement verification.
- No customer financial information.
- No production payment routing.

---

# Roadmap

- [x] Project bootstrap
- [x] Initial architecture
- [x] README documentation
- [x] Synthetic XML fixture
- [x] Synthetic MT103 fixture
- [x] Python engine scaffold
- [x] Unit test foundation
- [x] GitHub Actions CI
- [x] PACS008 parser implementation
- [x] MT103 parser implementation
- [x] Adapter layer
- [x] Canonical transaction model
- [x] Basic validation rules
- [x] Processing pipeline
- [x] CLI implementation
- [x] Parser contracts
- [x] Source-verified technical documentation
- [x] Phase 5.3 format contract hardening

- [ ] Advanced XML parser
- [ ] Expanded MT103 parser
- [ ] Normalized schema development
- [ ] Advanced validation framework
- [ ] Mapping research matrix
- [ ] Expanded transaction state engine
- [ ] Audit event system
- [ ] Advanced JSON reporting
- [ ] CLI enhancements
- [ ] Expanded test coverage

---

# Disclaimer

This repository is an educational, research, and software engineering simulation project.

It is **not a banking system**, SWIFT terminal, payment gateway, settlement infrastructure, fund-verification service, or financial institution interface.

All included messages and transaction data are synthetic.

Simulation results do not verify funds, confirm transfers, prove settlement, or execute financial transactions.

---

## ☕ Support the Project

If this project has helped your research, learning, or security operations, consider supporting its continued development.

<div align="center">

<a href="https://www.paypal.com/paypalme/bungtempong99">
<img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000">
</a>

</div>

Your support helps sustain development, improve documentation,
maintain existing projects, build new tools, and dedicate more time
to open-source work.

---

<div align="center">

### BUILD · SECURE · ANALYZE · INNOVATE

**KONGALI1720 — Engineering Beyond Boundaries**

</div>
