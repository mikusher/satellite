package io.github.mikusher.verification;

import io.github.mikusher.satellite.egress.DataCategory;
import io.github.mikusher.satellite.egress.DataClassification;
import io.github.mikusher.satellite.egress.EgressEnvelope;
import io.github.mikusher.satellite.egress.Key;
import io.github.mikusher.satellite.egress.policy.EgressProcessor;
import io.github.mikusher.satellite.egress.policy.EgressReport;
import io.github.mikusher.satellite.egress.policy.EgressSink;

import java.util.Map;

/** An executable example using synthetic data only. */
public final class Quickstart {
    private Quickstart() {}

    public static void main(String[] args) {
        Key<String> userId = Key.string("user.id")
                .classifiedAs(DataClassification.PUBLIC);
        Key<String> email = Key.string("user.email")
                .classifiedAs(DataClassification.CONFIDENTIAL)
                .category(DataCategory.PERSONAL_DATA);
        Key<String> token = Key.string("auth.token")
                .classifiedAs(DataClassification.RESTRICTED)
                .category(DataCategory.CREDENTIAL);

        EgressEnvelope envelope = EgressEnvelope.builder()
                .put(userId, "user-123")
                .put(email, "user@example.com")
                .put(token, "example-token")
                .build();

        EgressReport report = EgressProcessor.secureDefaults()
                .process(envelope, EgressSink.LOG, "request-log");

        Map<String, Object> output = report.getOutput();
        if (!output.equals(Map.of("user.id", "user-123", "user.email", "[REDACTED]"))) {
            throw new IllegalStateException("Unexpected policy output");
        }
        System.out.println(output);
    }
}
