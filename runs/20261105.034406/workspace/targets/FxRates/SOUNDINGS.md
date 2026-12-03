# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | ARCHITECTURE.md | app-factory-contract | The application factory and module-level app are importable, and the published helper creates a FastAPI TestClient. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | ARCHITECTURE.md | factory-is-independent-of-feature-routes | The foundation factory responds as a FastAPI application before feature routes are added. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | DATABASE.md | rates-get-roundtrip | The generated get operation retrieves a rate by its unique date and currency key after it has been stored. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | DATABASE.md | rates-list-roundtrip | The generated list operation returns stored rates in ascending date and currency order and preserves the supplied rate text. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | DATABASE.md | rates-upsert-replaces | The generated upsert operation atomically replaces the stored text for an existing date and currency key. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-CLI-Foundation.md | cli-entrypoints | The root executable exists and the CLI main and in-process runner expose their declared interfaces. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-CLI-Foundation.md | cli-runner-tuple | The in-process runner returns an exit code and captured output streams for a command invocation. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Loader.md | loader-preserves-text | The loader stores supplied published rate text without normalization and replaces a matching stored rate. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Loader.md | loader-rejects-without-writing | A malformed rate in any row rejects the complete file before its valid earlier row can be stored. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Currencies.md | currencies-endpoint | The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Currencies.md | currencies-empty-store | An empty rates store produces an empty currency list while retaining EUR as the base. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Health-Stats.md | health-endpoint | The health route is reachable and returns the service health response. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Health-Stats.md | stats-empty-store | Statistics report zero counts and null date bounds when the configured rates store has no rows. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Health-Stats.md | stats-populated-store | Statistics count the supplied publication dates and rows and derive their date bounds from stored data. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Rates.md | rates-effective-date | A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Rates.md | rates-latest | The latest route returns rates from the latest seeded publication and identifies the request as latest. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Rates.md | rates-errors | The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Convert.md | convert-derived-values | Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-Convert.md | convert-validation-and-missing-rate | Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-History.md | history-range | The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-History.md | history-empty-range | A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-API-History.md | history-errors | Malformed date bounds receive 422, while a currency with no stored history receives 404. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-Database-Init.md | init-uses-selected-store | The explicit init command creates a newly selected database store and succeeds again when repeated. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-Database-Init.md | init-preserves-existing-rate | Reinitialization preserves an existing rate in the selected database. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Fetch.md | fetch-success-with-stub | Fetch extracts the expected CSV member from a stubbed ZIP download and loads its rates. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Fetch.md | fetch-download-failure | A failing stubbed download returns the operational failure exit code without writing rate data. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Load-Command.md | load-command-summary | A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Load-Command.md | load-command-usage | The load command rejects a missing file argument with the source-defined usage exit code. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Load-Command.md | load-command-operational-error | The load command reports an unreadable file with the source-defined operational exit code. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-ECB-Load-Command.md | load-command-rejected-file | A file with an invalid rate is rejected with the source-defined rejected-file exit code. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | FEATURE-Test-Suite.md | test-runner-contract | The project's POSIX test runner executes the pytest suite and returns success when the suite passes. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
| ✓ PASS | VERIFICATION.md | supplied-grader | The completed application passes every check in the supplied FxRates grader. | yes |  |  |  |  | 2026-11-05T04:33:33+00:00 |
