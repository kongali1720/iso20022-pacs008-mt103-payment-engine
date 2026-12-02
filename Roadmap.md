# Roadmap

This roadmap distinguishes implemented capabilities from release preparation and future standards-compliance work.

## Core Foundation

- [x] Project bootstrap
- [x] Initial architecture
- [x] README documentation
- [x] Synthetic XML fixture
- [x] Synthetic MT103 fixture
- [x] Python engine scaffold
- [x] Unit test foundation
- [x] GitHub Actions CI foundation
- [x] PACS.008 parser implementation
- [x] MT103 parser implementation
- [x] Adapter layer
- [x] Canonical transaction model
- [x] Basic validation rules
- [x] Processing pipeline
- [x] Core CLI implementation
- [x] Parser contracts
- [x] Source-verified technical documentation
- [x] Phase 5.3 format contract hardening

## Phase 6 — Payment Engine Expansion

- [x] Namespace-aware defensive XML message parsing
- [x] MT103 field extraction and parsing helpers for synthetic FIN text
- [x] Phase 6 normalized record schema
- [x] Extensible validation with severity and rule identifiers
- [x] Indicative PACS.008–MT103 mapping research matrix
- [x] Transaction state transition helper
- [x] Append-only in-memory audit event collection
- [x] Synthetic JSON reporting and report export utilities
- [x] Independent Phase 6 CLI
- [x] Phase 6 regression tests
- [x] Phase 6 technical documentation
- [x] Phase 6 source merged into `main`
- [x] Phase 6 documentation merged into `main`

## Phase 6.1 — Hardening and Integration

- [x] Audit the hardening patch against Phase 6 source
- [x] Reconcile MT103 parser API compatibility
- [x] Add MT103 party-field parsing and tag-priority handling
- [x] Add XML byte-limit argument validation
- [x] Improve malformed XML and CLI input error handling
- [x] Integrate hardening regression tests into the main test suite
- [x] Verify combined regression and hardening suite: **92 passed**
- [x] Update CLI, MT103, testing, and coverage documentation
- [x] Merge Phase 6.1 hardening into `main`

## Repository Hygiene and Release Preparation

- [x] Separate development test dependencies from runtime requirements
- [x] Align GitHub Actions workflows on the pytest test suite
- [x] Ignore known local backup and staging artifacts
- [x] Verify all four GitHub Actions workflows pass on the release-preparation PR
- [x] Review and document the alpha release scope and limitations
- [x] Merge CI and repository-hygiene updates into `main` — PR #12
- [x] Re-verify GitHub Actions on the merged `main` commit
- [x] Publish the first version tag and pre-release — [v0.1.0-alpha.1](https://github.com/kongali1720/iso20022-pacs008-mt103-payment-engine/releases/tag/v0.1.0-alpha.1)

**Published release:** `v0.1.0-alpha.1` — experimental alpha pre-release for development, testing, and technical evaluation. It is not a certification or production-ready banking/payment system.

## Phase 6.2 — ISO 20022 XSD Validation Foundation

**Status:** Initial local-schema validation foundation implemented on `feature/phase-6.2-xsd-validation`; authoritative ISO 20022 schema selection and community-specific coverage remain open.

- [x] Add an optional XSD validation module without changing the default Phase 6 XML parser
- [x] Accept a caller-supplied local, self-contained XSD file
- [x] Disable network access, DTD loading, and entity resolution in the XSD validation parser
- [x] Add optional PACS.008 CLI integration through `--xsd`
- [x] Add synthetic XSD regression tests for valid and invalid XML
- [x] Support contained local XSD imports/includes while rejecting remote references and path traversal
- [x] Add named CLI profiles for ISO current PACS.008 V14 and CBPR+ base PACS.008 V08
- [x] Add an official-schema downloader with local SHA256 provenance manifest
- [ ] Add community-specific CBPR+ SR2026 usage-guideline validation
- [x] Verify complete test suite: **102 passed** on Python 3.10, 3.11, and 3.12 (PR #14 CI)
- [ ] Select the target PACS.008 message version and intended user-community profile
- [ ] Review schema provenance, versioning, and redistribution/licensing constraints before bundling official schema assets
- [ ] Add support for approved multi-file schema packages and controlled local imports/includes
- [ ] Expand tests against the selected authoritative PACS.008 schema and relevant usage guidelines
- [ ] Document supported schema versions, validation limitations, and reproducible test instructions

## Future Development

- [ ] Full ISO 20022 XSD/schema validation
- [ ] Broader CBPR+ message coverage
- [ ] More comprehensive MT103/FIN parsing and validation
- [ ] Standards-reviewed PACS.008–MT103 mapping coverage
- [ ] Expanded cross-field and business-rule validation
- [ ] Extended transaction lifecycle and persistence
- [ ] Persistent audit event storage
- [ ] Richer reporting formats and operational metrics
- [ ] Further CLI integration and usability improvements
- [ ] Expanded integration, security, and performance testing

## Scope and Limitations

Phase 6 and Phase 6.1 provide local parsing, normalization, validation helpers, state transitions, in-memory audit events, JSON reporting, and defensive input handling for synthetic payment-message analysis.

The Phase 6 XML parser is namespace-aware and applies input-size and DTD/entity checks; it is not a substitute for full ISO 20022 XSD validation. The MT103 module provides field extraction and conservative party-field helpers; it is not a complete FIN specification implementation. The mapping matrix is indicative and requires standards review before being treated as authoritative. Audit events are in-memory, not persistent.

The engine does not connect to banks or the SWIFT network, authenticate bank-originated messages, establish account ownership, prove funds availability, perform settlement, or execute financial transactions.

**Current milestone:** `v0.1.0-alpha.1` is published as a GitHub pre-release from `main`. Phase 6 and Phase 6.1 are merged; repository hygiene and CI/release preparation are complete.  
**Next milestone:** Phase 6.2 — ISO 20022 XSD validation foundation.
