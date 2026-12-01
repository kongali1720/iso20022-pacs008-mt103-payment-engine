# Roadmap

This roadmap distinguishes implemented Phase 6 capabilities from follow-up hardening and broader standards-compliance work.

## Core Foundation

- [x] Project bootstrap
- [x] Initial architecture
- [x] README documentation
- [x] Synthetic XML fixture
- [x] Synthetic MT103 fixture
- [x] Python engine scaffold
- [x] Unit test foundation
- [x] GitHub Actions CI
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
- [x] Project test suite verified: **66 passed**

## Phase 6.1 — Hardening and Integration

- [ ] Audit the separate hardening patch against the Phase 6 source in `main`
- [ ] Reconcile parser API and test compatibility
- [ ] Add and test MT103 party-field priority handling
- [ ] Expand malformed-input and edge-case tests
- [ ] Integrate approved hardening tests into the main test suite
- [ ] Re-run regression tests and verify compatibility
- [ ] Update technical documentation after integration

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

Phase 6 currently provides local parsing, normalization, validation helpers, state transitions, in-memory audit events, and JSON reporting for synthetic payment-message analysis.

The Phase 6 XML parser is defensive and namespace-aware; it is not a substitute for complete ISO 20022 XSD validation. The MT103 module provides field extraction and parsing helpers; it is not a complete FIN specification implementation. The mapping matrix is indicative and requires standards review before being treated as authoritative. Audit events are in-memory, not persistent.

The engine does not connect to banks or the SWIFT network, authenticate bank-originated messages, establish account ownership, prove funds availability, perform settlement, or execute financial transactions.

**Current milestone:** Phase 6 is merged into `main`.  
**Next milestone:** Phase 6.1 — Hardening and Integration.
