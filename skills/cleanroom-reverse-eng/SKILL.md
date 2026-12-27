---
name: cleanroom-reverse-eng
description: Structured ethical methodology for analyzing legacy applications, extracting exact domain business rules, and rewriting cleanly in modern Go, Rust, Python, or TypeScript with behavioral parity.
---

# Clean-Room Reverse Engineering & Legacy Modernization

Use when migrating undocumented legacy systems (Delphi, Win32, older accounting/ERP suites) into maintainable modern stacks without breaking edge-case business logic.

## 1. Boundary & Artifact Mapping
- Document binary/runtime interfaces first: file formats, SQL/Jet/DBF schemas, IPC/network protocols, config keys, and decimal rounding behaviors (banker's rounding vs half-up).
- Never guess undocumented tax, ledger, or precision rules — capture real input/output fixtures from the running legacy artifact as golden test vectors.

## 2. Behavioral Golden-Parity Harness
- Build a standalone parity suite (`JSON` fixture inputs -> expected outputs/checksums) before writing replacement modules.
- Preserve exact domain invariants (date/calendar quirks such as Jalali leap years, currency scaling, retry semantics) while upgrading insecure crypto, auth, and UI layers.

## 3. Strangler Fig Rollout
- Replace modules behind stable interfaces one vertical slice at a time; run legacy and modern implementations side-by-side in shadow verification before cutting over production traffic.
