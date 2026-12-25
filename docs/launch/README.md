# OSS launch checklist (draft)

The 2.x branch is a development preview. It is not a stable release or a claim of production readiness. See [release readiness](../release-readiness.md) and [release process](../release-process.md).

## Before posting

- [ ] Review and merge the documentation PR after checks pass.
- [ ] Confirm a clean clone can run the README quickstart.
- [ ] Upload [social-preview.png](../../assets/social-preview.png) in repository settings, if desired.
- [ ] Suggested About: "Typed dynamic data and policy-controlled application egress for Java." Suggested topics: java, appsec, data-protection, observability, opentelemetry, jackson, open-source.
- [ ] Decide whether to seek early engineering feedback now, or complete the existing release gates and publish a version first. Do not claim Maven Central distribution or stable release availability before verification.
- [ ] Review and personalize [drafts](posts.md), verify current community rules and disclose AI assistance where required.

## Audience and order

| Channel | Angle | Timing |
| --- | --- | --- |
| LinkedIn | AppSec / safe observability design | First, after quickstart and preview are ready |
| r/java | Specific Java API design question | After confirming community rules and account participation |
| X | Short project introduction with one image | After LinkedIn; respond to genuine feedback |
| DEV Community | Technical article about application boundary decisions | After validating examples and review; educational, not an advertisement |
| Java newsletters (e.g. Java Weekly) | Reproducible technical article or release | Once the article or stable artifact is available |
| Local Java user groups / OWASP chapters | Technical talk or demo, with organizer consent | After gathering initial feedback |
| Show HN | Personal explanation of a non-trivial, runnable project | Only once easy to try; author must write the submission personally |

## Rules checked 2026-12-21

- [LinkedIn Professional Community Policies](https://www.linkedin.com/legal/professional-community-policies): genuine identity, constructive and professional content; avoid deceptive claims and repetitive promotion.
- [X authenticity policy](https://help.x.com/en/rules-and-policies/authenticity): no artificial amplification, unsolicited mass engagement or repetitive spam.
- [Reddit spam policy](https://support.reddithelp.com/hc/en-us/articles/360043504051-Spam): no repeated unsolicited mass engagement. [r/java rules](https://www.reddit.com/r/java/about/rules) and [r/opensource rules](https://www.reddit.com/r/opensource/about/rules) pages were reachable but not fully rendered; exact current rules remain unverified. A [historical r/java moderator thread](https://www.reddit.com/r/java/comments/1cnyynq) says initial self-promotional posts are disallowed and participation is required; check current sidebar, AI policy, flair and posting threads or obtain moderator approval before posting. Do not post the same message across subreddits.
- [DEV AI guidelines](https://dev.to/guidelines-for-ai-assisted-articles-on-dev) and [AI disclosure feature](https://dev.to/devteam/introducing-ai-disclosure-on-dev-tools-for-nuance-clarity-and-better-feeds-34mk): disclose assistance with the appropriate tier; review factual accuracy; AI-assisted posts must add educational value and must not primarily promote a brand, business or program. Do not use AI to generate comments. If the draft remains primarily promotional, do not publish it there.
- [HN guidelines](https://news.ycombinator.com/newsguidelines.html) and [Show HN](https://news.ycombinator.com/showhn.html): do not post AI-generated or AI-edited text, automate posts, solicit votes, or submit projects that cannot readily be tried. No submission draft is provided for HN.

## Measure genuine adoption

Track monthly GitHub traffic, stars and forks as secondary signals. Record actual external integrations, issues from independent users, contributors, published package downloads and downstream dependents when measurable. Do not infer use from stars, CI clones or internal PR counts.
