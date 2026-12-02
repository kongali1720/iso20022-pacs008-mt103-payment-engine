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

<p align="center">
<b>Latest Release: <a href="https://github.com/kongali1720/iso20022-pacs008-mt103-payment-engine/releases/tag/v0.1.0-alpha.1">v0.1.0-alpha.1 · Alpha Pre-release</a></b>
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
├── .github/
│   └── workflows/
│       ├── phase2-quality.yml
│       ├── phase3-integration.yml
│       ├── phase4-regression.yml
│       └── python-ci.yml
├── docs/
├── examples/
├── src/
│   └── payment_engine/
│       ├── adapters/
│       ├── core/
│       ├── models/
│       ├── validation/
│       ├── phase6/
│       │   ├── audit.py
│       │   ├── cli.py
│       │   ├── mapping.py
│       │   ├── mt103.py
│       │   ├── reporting.py
│       │   ├── schema.py
│       │   ├── state.py
│       │   ├── validation.py
│       │   └── xml_parser.py
│       ├── cli.py
│       ├── engine.py
│       └── integration.py
├── tests/
│   ├── test_phase6.py
│   ├── test_phase6_hardening.py
│   └── test_*.py
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── Roadmap.md
└── README.md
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

## Install runtime requirements

The core engine uses the Python standard library:

```bash
python -m pip install -r requirements.txt
```

## Install development and test requirements

```bash
python -m pip install -r requirements-dev.txt
```

## Run the complete test suite

```bash
PYTHONPATH=src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests -q
```

This runs both the existing `unittest.TestCase` tests and the pytest-based Phase 6 tests.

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

## Phase 6 synthetic analysis CLI

The Phase 6 CLI is separate from the legacy/core CLI:

```bash
PYTHONPATH=src python -m payment_engine.phase6.cli --format PACS008 --input examples/pacs008/sample-pacs008.xml
PYTHONPATH=src python -m payment_engine.phase6.cli --format MT103 --input examples/mt103/sample-mt103.txt --output /tmp/mt103-report.json
```

## Optional PACS.008 XSD Validation

The XSD validator is an optional layer. It does not change the default parser behavior, and the repository does not bundle an ISO 20022 schema.

Install the optional validation dependency:

```bash
python -m pip install "lxml>=5.3,<7"
```

Validate a PACS.008 XML file against a local, self-contained XSD supplied by the developer:

```bash
PYTHONPATH=src python -m payment_engine.phase6.cli \
  --format PACS008 \
  --input examples/pacs008/sample-pacs008.xml \
  --xsd /path/to/approved-pacs008-schema.xsd
```

The result is reported in JSON metadata as `xsd_validation`; schema failures produce validation issues and exit code `2`. The validator supports a single local XSD or a local schema package with relative imports/includes contained within the selected schema directory. Remote schema references, absolute paths, and path traversal are rejected. Select the schema version and usage rules for the intended community from the [official ISO 20022 message catalogue](https://www.iso20022.org/catalogue-messages). A successful XSD check establishes structural validity against that supplied schema only; it does not establish community-rule, business-rule, SWIFT, bank, or production compliance.

---

# Official PACS.008 XSD Profiles

Fetch the official ISO 20022 schemas locally:

```bash
bash scripts/fetch_official_pacs008_xsds.sh
```

Available profiles:

| CLI profile | Base message version | Purpose |
|---|---|---|
| `iso-current-v14` | `pacs.008.001.14` | Current ISO 20022 catalogue definition |
| `cbprplus-base-v08` | `pacs.008.001.08` | CBPR+ base message version |

Example using the current ISO catalogue version:

```bash
PYTHONPATH=src python -m payment_engine.phase6.cli \
  --format PACS008 \
  --input /path/to/synthetic-pacs008.xml \
  --xsd-profile iso-current-v14
```

Example using the CBPR+ base-message XSD:

```bash
PYTHONPATH=src python -m payment_engine.phase6.cli \
  --format PACS008 \
  --input /path/to/synthetic-cbprplus-pacs008.xml \
  --xsd-profile cbprplus-base-v08
```

The downloaded XSD files and their SHA256 provenance manifest are stored under
`schemas/official/`. This directory is intentionally excluded from Git; each
developer fetches the published schema files from the ISO 20022 catalogue.

**Important:** The CBPR+ profile here means structural validation against the
`pacs.008.001.08` base XSD. It does not validate every CBPR+ Usage Guideline,
SR2026 change request, network rule, bank rule, or production requirement.
Those rules require a separate community-specific validation layer.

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

- [x] Core engine foundation and parser contracts
- [x] PACS.008 and synthetic MT103 parser implementation
- [x] Adapter layer, canonical model, validation, and processing pipeline
- [x] Phase 6 parser, normalized schema, mapping helpers, state, audit, reporting, and independent CLI
- [x] Phase 6.1 MT103 party-field and XML/CLI hardening
- [x] Phase 6 and Phase 6.1 regression tests — **92 passed**
- [x] Technical documentation and roadmap synchronization
- [x] Align GitHub Actions dependencies and test execution
- [x] Verify all four GitHub Actions workflows on the release-preparation PR
- [x] Merge CI and repository-hygiene updates into `main` (PR #12)
- [x] Re-verify GitHub Actions on the merged `main` commit
- [x] Publish the first versioned pre-release: [v0.1.0-alpha.1](https://github.com/kongali1720/iso20022-pacs008-mt103-payment-engine/releases/tag/v0.1.0-alpha.1)
- [x] Begin Phase 6.2 — ISO 20022 XSD validation foundation (optional local XSD validator and PACS.008 CLI integration implemented)

The current release is **v0.1.0-alpha.1 (Pre-release)**. See [Roadmap.md](Roadmap.md) for implementation status, limitations, and the Phase 6.2 plan.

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
