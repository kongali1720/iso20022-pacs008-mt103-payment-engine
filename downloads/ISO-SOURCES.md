# ISO 20022 Source Register

Inspection and documentation date: **2026-12-02**

This register distinguishes the official source-owner portals from files inspected in the local development workspace. It does not grant permission to redistribute source files.

## 1. ISO 20022 current message catalogue

**Official source:** [ISO 20022 Message Definitions](https://www.iso20022.org/iso-20022-message-definitions?business-domain%5B0%5D=1&search=pacs.008)

The ISO 20022 catalogue provides approved message definitions and makes available message-set documentation (MDR and, where applicable, MUG), schemas, examples when supplied, and Business Application Header documentation.

The current catalogue was inspected for PACS.008.001.14. The local project copy was found in two separately downloaded ISO archive packages and the two extracted XSD files matched byte-for-byte.

- Message identifier: `pacs.008.001.14`
- Message name: `FIToFICustomerCreditTransferV14`
- Namespace: `urn:iso:std:iso:20022:tech:xsd:pacs.008.001.14`
- Local project path: `schemas/official/iso-current-v14/pacs.008.001.14.xsd`
- Local XSD compilation: successful using `lxml`
- Local SHA-256: see [SHA256SUMS.txt](SHA256SUMS.txt)

The XSD file is excluded from the repository. Obtain it from the official catalogue and check its terms before any redistribution.

## 2. ISO 20022 messages archive — PACS.008.001.08

**Official source:** [ISO 20022 Messages Archive — search PACS.008](https://www.iso20022.org/catalogue-messages/iso-20022-messages-archive?search=pacs.008)

The archive lists **Payments Clearing and Settlement V09**, archived on **2019-02-01**, including:

- Message identifier: `pacs.008.001.08`
- Message name: `FIToFICustomerCreditTransferV08`
- Submitting organisation shown in the archive: SWIFT

Select the message set in the official archive and use its schema download entry. Do not substitute the V14 XSD for the V08 message.

## 3. Swift MyStandards — CBPR+ usage guidelines

**Official source:** [Swift MyStandards](https://www.swift.com/products/mystandards)

Swift describes MyStandards as a collaborative standards and usage-guideline platform. Its CBPR+ content specifies how ISO 20022 base messages are used for cross-border payments and cash reporting on the Swift network.

A usage guideline is a constrained/customised use of a base standard. Swift's documentation identifies CBPR+ PACS.008.001.08 as a usage guideline derived from the ISO PACS.008.001.08 base message.

Important access notes:
- Available content and download/export functions depend on the content owner's sharing settings and the MyStandards licence.
- Obtain the required CBPR+ guideline release and its schema/export artefacts through the official MyStandards workspace.
- Keep the base ISO schema and CBPR+ usage-guideline validation as separate validation layers.

## 4. Local CBPR+ sample inspection

Sample path in the local research workspace:

`ISO20022_CBPR+_Package_DEUT257387094020_20251211_152230/ISO20022_CBPR+_DEUT257387094020/pacs.008.001.08_customer_credit_transfer.xml`

Observed elements and namespaces:

| Element | Namespace |
|---|---|
| `BizMsg` | `urn:iso:std:iso:20022:tech:xsd:head.003.001.01` |
| `AppHdr` | `urn:iso:std:iso:20022:tech:xsd:head.001.001.03` |
| `Document` | `urn:iso:std:iso:20022:tech:xsd:pacs.008.001.08` |
| `FIToFICstmrCdtTrf` | `urn:iso:std:iso:20022:tech:xsd:pacs.008.001.08` |

The inspected local package did not contain:
- `pacs.008.001.08*.xsd`
- `head.001.001.03*.xsd`
- `head.003.001.01*.xsd`

This is a record of the inspected package, not a claim that these schemas are unavailable from the official source portals.

## 5. Retrieval and verification checklist

For each schema or guideline export, record:

- [ ] Official source URL and source owner
- [ ] Message identifier and version
- [ ] Target namespace
- [ ] Retrieval date
- [ ] Licence/access terms reviewed
- [ ] XSD include/import dependencies inspected
- [ ] SHA-256 checksum recorded
- [ ] Schema compiled locally with network access disabled
- [ ] Synthetic valid and invalid XML test cases executed
- [ ] CBPR+ usage-guideline checks kept distinct from base XSD validation

## 6. Validation boundary

Passing an ISO base XSD validates structure against that XSD only. It does not independently establish CBPR+ usage-guideline compliance or acceptance by Swift, a bank, or a payment system.
