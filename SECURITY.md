# Security Policy

## Supported code

Satellite 2.x is the active development line (`2.0.0-SNAPSHOT` at present); it is not a stable published release. Review the [release readiness checklist](docs/release-readiness.md) before adoption. Security fixes should preserve the documented security boundaries and fail-closed behavior.

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability.

Use [GitHub private vulnerability reporting](https://github.com/mikusher/satellite/security/advisories/new) when available. Include:

- affected module and version/commit;
- minimal reproduction steps;
- security impact;
- whether untrusted input is required;
- suggested mitigation when known.

If private reporting is unavailable, contact the repository owner through the project metadata and avoid publishing exploit details.

## Security model

Satellite treats outbound data movement as an explicit policy boundary.

The default Egress policy is fail-closed for credentials, secrets and restricted data.

Current guarantees include:

- denied values are omitted from sink output;
- privacy violations do not contain protected values;
- positive egress rules require sink + purpose;
- sensitive values cannot be emitted raw to observability sinks;
- HMAC tokenization requires at least 32 bytes of secret material;
- conflicting external key definitions are rejected;
- the Satellite Data bridge rejects unclassified fields by default;
- schema-backed bridge conversion validates required fields;
- ergonomic APIs preserve sink + purpose requirements and non-bypassable observability guardrails;
- secure adapter factories use the same fail-closed processor as direct Egress processing;
- PMAP/XML parsing disables DTD/external entities and enforces finite resource budgets;
- release publishing does not run on ordinary pushes.

## Non-goals

Satellite is not a substitute for authorization, encryption, secrets management, endpoint DLP, consent management or full taint/data-flow analysis.

Classification is application-provided metadata and must be reviewed like any other security policy. Applications must integrate the processor or supported adapters at each relevant boundary; arbitrary logging, serialization and networking outside these paths are not intercepted.

## Dependency and supply-chain security

CodeQL is configured for Java. The Maven reactor generates a CycloneDX SBOM during `verify`. Dependency review runs when GitHub Dependency Graph is available. Release publication refuses snapshot versions.
