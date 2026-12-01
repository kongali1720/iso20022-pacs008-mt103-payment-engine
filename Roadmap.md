# Roadmap

This page separates source-confirmed implemented behavior from roadmap items documented in the repository README. Roadmap checkboxes should be re-reviewed when code changes.

## Implemented in inspected code
- [x] Synthetic PACS.008-style XML parser
- [x] Synthetic MT103 text parser
- [x] Basic field extraction
- [x] Canonical transaction model
- [x] Adapter layer and parser discovery
- [x] Local basic validation
- [x] Processing pipeline with success/rejection result
- [x] CLI argument parsing and JSON output
- [x] Parser and integration tests present

## README-listed future work
- [ ] Advanced XML parser
- [ ] Expanded MT103 parser
- [ ] Further normalized schema development
- [ ] Expanded validation framework
- [ ] Mapping research matrix
- [ ] Additional transaction-state work
- [ ] Audit event system expansion
- [ ] JSON reporting enhancements
- [ ] CLI enhancements
- [ ] Expanded test coverage

## Disclaimer
Roadmap items are planning statements, not promises or implementation evidence. Reconcile this list against the current repository before release.

## Phase 6 — Verified Implementation Status

Phase 6 implementation is present under `src/payment_engine/phase6/`. The verified component inventory includes XML parsing, MT103 parsing, schema handling, validation, mapping, state handling, audit, reporting, and CLI modules. The project test suite completed successfully with **66 passed** using the command below. This verification does not claim bank connectivity, SWIFT network access, payment execution, settlement, or proof of funds. Any remaining roadmap items must be checked against source before being marked complete.
