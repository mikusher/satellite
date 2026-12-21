# Publication drafts (English)

These are drafts for human review, not published posts. Confirm the current repository and rules before use. Be transparent about authorship and AI assistance where required. No stable 2.x package is advertised.

## LinkedIn

Sensitive data can leave an application through ordinary code paths: a log statement, a trace attribute, or an object passed to a JSON serializer.

I've been working on Satellite, an MIT-licensed Java library that lets applications classify data and evaluate an output policy for a particular sink and purpose.

For example, the default log policy can keep a public user ID, redact a confidential email address, and omit a credential. The policy output is explicit, so the caller still needs to use it at the boundary.

Satellite includes adapters for SLF4J, Jackson and OpenTelemetry. The current 2.x version is a development preview you can build from source.

I'd appreciate feedback from Java and AppSec engineers: where would you integrate this kind of policy in your application, and what would make it practical to adopt?

https://github.com/mikusher/satellite

#Java #AppSec #OpenSource #Observability

## Reddit (r/java, only where permitted)

Title: How do you enforce data-handling policies across Java logs, JSON and traces?

I'm working on an open-source Java library called Satellite and would appreciate feedback on its approach.

The API uses typed keys with classifications, an envelope for values, and an output policy that takes a sink and purpose. A public ID can pass to a log, while personal information is redacted and a credential is omitted. The library produces approved output; it doesn't intercept unrelated application code.

I'm interested in the tradeoffs around explicit application integration versus framework-specific filters. Would you prefer a shared policy API, or does the coupling make this difficult in a real Java service? What integration points would you want to see tested?

I'm the maintainer. The 2.x code is still a development preview, with a source-build quickstart: https://github.com/mikusher/satellite

## X

I'm working on Satellite, an MIT-licensed Java library for typed data and output policies. Think public ID allowed, email redacted, credential omitted from a log. The 2.x preview builds from source. Java/AppSec feedback welcome: https://github.com/mikusher/satellite

## DEV Community (educational article draft)

Title: Making Java application data boundaries explicit

A Java service can have legitimate reasons to use the same field in multiple places. A customer email might be needed by a provider but unnecessary in request logs or trace attributes. A single global mask cannot express every allowed use.

### Model the boundary

One approach is to separate the classification of a field from the destination and purpose of the operation. For each value, ask: what is this data, where is it going, and why? Define a conservative fallback when the purpose is unknown or a decision fails.

### Work through a synthetic example

A public user identifier can be useful for correlating events. A confidential email can be represented by a redaction marker in logs, while a credential should be omitted under the default policy. The approved output can be checked independently of the original envelope.

In Satellite, my experimental Java implementation of this pattern, the runnable example uses an EgressEnvelope and EgressProcessor.secureDefaults().process(envelope, EgressSink.LOG, "request-log"). The expected map is `{user.id=user-123, user.email=[REDACTED]}`. The example lives in the [verification project](https://github.com/mikusher/satellite/tree/master/verification). The JSON serializer and telemetry adapters are separate integration points.

### What this does not solve

Classification is application-provided metadata. If a value is classified incorrectly, or a code path bypasses the policy processor, the design cannot guarantee safe output. This approach also does not replace authorization, secret management or an information-flow analysis. Integrations should be tested at the actual output boundary, including the denied cases and failures.

A useful next step is to write a regression test that checks the actual log event or exported span rather than just the intermediate map. Satellite's independent consumer tests show examples of in-process Logback and OpenTelemetry SDK checks with synthetic values.

Disclosure: This draft was prepared with AI assistance; the maintainer should verify and revise the article before publishing and select the appropriate DEV disclosure tier.
