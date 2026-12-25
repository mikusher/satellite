# Contributing to Satellite

Satellite 2.x is under development. Contributions that improve usability, policy correctness, integration examples and reproducible evidence are welcome.

## Before opening a pull request

Use a normal GitHub issue for behavior questions, documentation problems and feature proposals. Include the commit/version, JDK, Maven version, affected module, expected behavior and a small synthetic reproduction. Never include production credentials, customer information or confidential logs. Report suspected security vulnerabilities privately using [SECURITY.md](SECURITY.md).

Fork the repository and create a focused branch. Preserve the independence of Satellite Data and Egress; only the bridge should depend on both. See [architecture](docs/architecture.md) and [security model](docs/security-model.md).

## Verify locally

With JDK 11 or later, Maven and Python 3 installed:

```bash
python3 scripts/check_module_boundaries.py
python3 -m unittest discover -s scripts/tests -v
mvn --batch-mode --no-transfer-progress verify
mvn --batch-mode --no-transfer-progress -DskipTests install
mvn --batch-mode --no-transfer-progress -f verification/pom.xml verify
```

CI exercises the reactor on Java 11, 17 and 21 and the independent consumer on Java 11 and 21. For policy changes, explain the affected sink, purpose and classification, verify both allowed and denied behavior, and avoid weakening fail-closed defaults. For documentation changes, keep executable examples aligned with tests.

Open a pull request against `master` with the problem, proposed change, evidence from checks actually run and any limitations. For publishing, follow the [controlled release process](docs/release-process.md); ordinary contributions do not require a published artifact.
