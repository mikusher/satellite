# Satellite

![Satellite — typed data and policy-controlled egress for Java](assets/social-preview.svg)

[![CI](https://github.com/mikusher/satellite/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/mikusher/satellite/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Java 11+](https://img.shields.io/badge/Java-11%2B-blue.svg)](docs/getting-started.md)

[Project website](https://mikusher.github.io/satellite/) · [Documentation](docs/getting-started.md) · [Quickstart](#quick-start)

**Control what leaves your Java application.** Satellite is an open-source Java library for typed dynamic data and explicit policies at application output boundaries. Define data classifications, then evaluate its permitted representation for a particular sink and purpose before writing logs, traces, JSON, or caller-managed network and storage output.

Two independent capabilities, with an optional bridge:

- **Satellite Data:** flexible data with typed retrieval and optional definitions.
- **Satellite Egress:** policy evaluation with `ALLOW`, `REDACT`, `TOKENIZE` and `DENY` decisions, plus adapters for SLF4J, Jackson and OpenTelemetry.

> **Development preview:** the current 2.x code uses the pre-stable candidate `2.0.0-rc.1`. Build from source; no stable 2.x release is available. See the [release readiness checklist](docs/release-readiness.md) before production adoption.

## Quick start

The example below sends synthetic data to a log policy. A public ID passes through, an email is redacted, and a credential is omitted.

```bash
git clone https://github.com/mikusher/satellite.git
cd satellite
mvn --batch-mode --no-transfer-progress -DskipTests install
mvn --batch-mode --no-transfer-progress -f verification/pom.xml -Dtest=QuickstartTest test
```

Requires JDK 11 or later and Maven. The [complete executable example](verification/src/main/java/io/github/mikusher/verification/Quickstart.java) is wired into the external-consumer test suite.

Define what each value means:

```java
Key<String> userId = Key.string("user.id")
        .classifiedAs(DataClassification.PUBLIC);

Key<String> email = Key.string("user.email")
        .classifiedAs(DataClassification.CONFIDENTIAL)
        .category(DataCategory.PERSONAL_DATA);

Key<String> token = Key.string("auth.token")
        .classifiedAs(DataClassification.RESTRICTED)
        .category(DataCategory.CREDENTIAL);
```

Create an envelope and process it for a log:

```java
EgressEnvelope envelope = EgressEnvelope.builder()
        .put(userId, "user-123")
        .put(email, "user@example.com")
        .put(token, "example-token")
        .build();

EgressReport report =
        EgressProcessor.secureDefaults()
                .process(envelope, EgressSink.LOG, "request-log");

System.out.println(report.getOutput());
```

Expected output:

```text
{user.id=user-123, user.email=[REDACTED]}
```

Policy decisions:

```text
user.id    -> ALLOW
user.email -> REDACT
auth.token -> DENY
```

For this envelope, sink and policy, the credential is absent from the approved output. Applications must use that output at their boundary; Satellite does not intercept unrelated log statements, serialization or network calls.

## Allow one specific use

Positive rules stay scoped to both sink and purpose:

```java
EgressPolicyEngine policy =
        EgressPolicyEngine.builder()
                .add(EgressRules.allow(
                        email,
                        EgressSink.NETWORK,
                        "account-provider",
                        "ACCOUNT_EMAIL_REQUIRED"))
                .withSecureDefaults()
                .build();
```

This allows the email for `NETWORK / account-provider`, not for unrelated purposes such as analytics.

## Dynamic data

Satellite Data works independently from Egress:

```java
SatelliteData data = new SatelliteData();

data.put("caseNumber", "C12.12343");
data.put("retry", 3);
data.put("active", true);

String caseNumber = data.getString("caseNumber");
int retry = data.getInt("retry");
boolean active = data.getBoolean("active");
```

Use `DataDefinition` when fields need structure, defaults or required values.

## Egress adapters

```java
Slf4jEgressLogger.secure(logger);
JacksonEgressSerializer.secure(objectMapper);
OpenTelemetrySpanAdapter.secure();
```

Custom processors remain available when you need your own policies, redactors or tokenizers.

## Security defaults

| Data | Default |
| --- | --- |
| `PUBLIC` | allow |
| `INTERNAL` | keep local; restrict external egress |
| `CONFIDENTIAL` | redact in observability; otherwise deny unless authorized |
| `RESTRICTED` | deny unless explicitly authorized |
| `CREDENTIAL` / `SECRET` | deny |

The Egress processor fails closed when no rule matches or policy evaluation fails, requires sink and purpose for positive rules, and rejects raw unclassified nested objects. The observability guardrails prevent raw sensitive values from being emitted through the supported path. These controls depend on correct classification and integration; see the [security model](docs/security-model.md) for boundaries and limitations.

## How the boundary works

```mermaid
flowchart LR
    A[Classified envelope] --> B[Policy and processor]
    B --> C[Approved output]
    B --> D[Decision metadata]
    C --> E[Caller or adapter]
```

The policy decision uses the value's classification and metadata alongside the target sink and purpose. Satellite is an application library, not network interception, automatic taint tracking or a substitute for authorization.

## Modules

| Module | Purpose |
| --- | --- |
| `satellite-data` | dynamic typed data and PMAP/XML |
| `satellite-egress-core` | keys, envelopes, metadata and schemas |
| `satellite-egress-policy` | policy and processing |
| `satellite-egress-observability` | SLF4J |
| `satellite-egress-jackson` | JSON / JSON Schema |
| `satellite-egress-opentelemetry` | OpenTelemetry |
| `satellite-data-egress-bridge` | optional Data → Egress bridge |

Satellite Data and Egress remain independent; only the bridge knows both.

## Documentation

- **[Getting Started](docs/getting-started.md)** — complete examples and expected output
- **[Egress Policy](docs/egress-policy.md)** — rules and custom policies
- **[Security Model](docs/security-model.md)** — classifications and guardrails
- **[Architecture](docs/architecture.md)** — modules and boundaries
- **[Release Readiness](docs/release-readiness.md)** — verification gates and known gaps
- **[Security Policy](SECURITY.md)** — vulnerability reporting

## Build

```bash
mvn --batch-mode --no-transfer-progress verify
```

Satellite 2.x is under active development.

## Contribute

Feedback from Java, AppSec and platform engineers is welcome. Share a small synthetic example, the expected behavior and your environment in an [issue](https://github.com/mikusher/satellite/issues/new). See [Contributing](CONTRIBUTING.md) for local checks and [Security](SECURITY.md) for private vulnerability reporting.

## License

[MIT](LICENSE)
