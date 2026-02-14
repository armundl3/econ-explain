# Testing Strategy (TDD + Spec-Driven)

## 1. Philosophy
- Spec-driven: write behavior specs first (feature scenarios + contracts).
- TDD loop for core modules: red -> green -> refactor.
- Integration tests for end-to-end confidence.

## 2. Test Pyramid
- Unit tests (largest): parsers, trend functions, prompt builders
- Integration tests: connector -> DB -> analysis pipeline
- End-to-end tests: chat question -> cited answer output

## 3. Required Test Suites
- `tests/unit/`
- `tests/integration/`
- `tests/e2e/`
- `tests/contracts/` (source schema contracts)

## 4. Acceptance Specs (Examples)
- Given latest BLS unemployment data, when asked for current unemployment, then answer cites latest date/value.
- Given stale Indeed data, when asked about hiring trend, then answer includes stale warning.
- Given missing series, then system returns graceful fallback response.

## 5. CI Gates
- All tests pass
- Coverage floor (start at 75%, raise later)
- Lint and type checks pass
- No merge without integration tests for changed modules

## 6. Test Data
- Versioned fixtures for each source
- Snapshot tests for stable report formats
