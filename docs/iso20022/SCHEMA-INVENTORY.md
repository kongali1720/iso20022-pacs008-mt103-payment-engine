# ISO 20022 Schema Inventory

## Purpose

Local schema inventory for the ISO 20022 PACS.008 and MT103
payment engine development.

Inspection date: 2026-12-02

## PACS.008.001.14

Status: Local XSD acquired and compiled successfully.

Namespace:

`urn:iso:std:iso:20022:tech:xsd:pacs.008.001.14`

Local schema:

`schemas/official/iso-current-v14/pacs.008.001.14.xsd`

Two downloaded ISO message archives contained the same
PACS.008.001.14 XSD.

SHA-256:

`e054014aabeb99ba0a59ddaaa9d925eb717f3c75e591551f246bddebc0764306`

The schema was parsed and compiled successfully using lxml.

No XSD include/import dependencies were detected.

The downloaded schema is excluded from Git distribution.
Users must obtain the applicable schema under its own
distribution terms.

## CBPR+ PACS.008.001.08

Status: XML sample located; XSD not yet acquired.

Sample:

`pacs.008.001.08_customer_credit_transfer.xml`

Observed XML structure:

- BizMsg: head.003.001.01
- AppHdr: head.001.001.03
- Document: pacs.008.001.08
- FIToFICstmrCdtTrf: pacs.008.001.08

Document namespace:

`urn:iso:std:iso:20022:tech:xsd:pacs.008.001.08`

No PACS.008.001.08 or corresponding Business Application
Header XSD was found in the inspected local package.

CBPR+ usage-guideline compliance has not been established.

## Test Evidence

Main repository test suite:

`106 passed`

Test environment:

- Python 3.10
- PYTHONPATH configured to `src`
- External pytest plugin autoload disabled

Command:

`PYTHONPATH="$PWD/src" PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q tests`

## Validation Scope

Base ISO XSD validation and CBPR+ usage-guideline validation
are separate validation responsibilities.

A successful base XSD validation does not independently
establish CBPR+ compliance.
