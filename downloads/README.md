# ISO 20022 Downloads & Official References

This directory is the project's **download index and provenance guide** for ISO 20022 schemas and related reference material.

> **This is not a mirror of ISO or Swift files.** Official XSDs, MDR/MUG documents, MyStandards exports, and downloaded archive bundles are not redistributed from this repository. Use the source-owner links below and follow their access and licensing terms.

## Official source portals

| Resource | Official source | Use |
|---|---|---|
| Current ISO 20022 message catalogue | [ISO 20022 Message Definitions](https://www.iso20022.org/iso-20022-message-definitions?business-domain%5B0%5D=1&search=pacs.008) | Current message definitions and their available schemas |
| Previous ISO message versions | [ISO 20022 Messages Archive](https://www.iso20022.org/catalogue-messages/iso-20022-messages-archive?search=pacs.008) | Archived message sets, including PACS.008.001.08 |
| Swift CBPR+ usage guidelines | [Swift MyStandards](https://www.swift.com/products/mystandards) | CBPR+ usage guidelines, exports, and testing capabilities; access depends on the content owner's sharing settings and the applicable licence |

For the source details and the exact version-selection notes, see [ISO-SOURCES.md](ISO-SOURCES.md).

## Local inspection snapshot

Inspection date: **2026-12-02**

| Message/schema | Finding | Current status |
|---|---|---|
| PACS.008.001.14 | XSD found in two inspected ISO archive packages; both copies had the same SHA-256 | Parsed and compiled locally |
| PACS.008.001.08 | CBPR+ sample XML found; its `Document` namespace is PACS.008.001.08 | Matching XSD not found in the inspected local package |
| head.001.001.03 | Used by the sample's `AppHdr` element | Header XSD not found locally |
| head.003.001.01 | Used by the sample's `BizMsg` envelope | Envelope XSD not found locally |

### PACS.008.001.14 local schema

- Namespace: `urn:iso:std:iso:20022:tech:xsd:pacs.008.001.14`
- Local path (not committed): `schemas/official/iso-current-v14/pacs.008.001.14.xsd`
- Local XSD compilation: successful with `lxml`
- SHA-256 reference: recorded in [SHA256SUMS.txt](SHA256SUMS.txt)

The schema is excluded from Git by the repository's `.gitignore`. The checksum identifies the exact local copy inspected during this project work; it is not a guarantee that every future catalogue download will have identical bytes.

### PACS.008.001.08 / CBPR+

The inspected sample is named `pacs.008.001.08_customer_credit_transfer.xml`. It contains:
- `BizMsg` in namespace `head.003.001.01`
- `AppHdr` in namespace `head.001.001.03`
- `Document` and `FIToFICstmrCdtTrf` in namespace `pacs.008.001.08`

No matching PACS.008.001.08 XSD or Business Application Header XSD was found in the inspected local package. The CLI profile mapping is therefore **not evidence that the V08 profile is ready to validate**.

## How to obtain the files

1. Open the relevant official ISO catalogue or archive link above.
2. Select the precise message set and message identifier (for example, `pacs.008.001.14` or the archived `pacs.008.001.08`).
3. Download the schema from the ISO catalogue where it is offered. Check the message version, namespace, and any schema dependencies.
4. For CBPR+ rules, open the applicable CBPR+ usage guideline in Swift MyStandards. Select the required release and export the available guideline/schema artefacts under the access terms shown there.
5. Keep downloaded source artefacts in the local `schemas/official/` or research workspace. Do not commit or redistribute them unless their terms expressly allow it.
6. Record the source URL, retrieval date, version, namespace, and SHA-256 before using a schema in validation.

A base ISO XSD check confirms XML structure against that schema. **It does not, by itself, prove CBPR+ usage-guideline, Swift network, bank, or production compliance.**

## Files in this directory

- [ISO-SOURCES.md](ISO-SOURCES.md) — source catalogue, version guidance, and inspection notes.
- [SHA256SUMS.txt](SHA256SUMS.txt) — checksum reference for the locally inspected PACS.008.001.14 XSD.

## Project scope

This repository supports local message parsing, schema validation experiments, mapping research, and synthetic tests. It does not connect to banks or Swift, verify funds, settle payments, or execute transfers.
