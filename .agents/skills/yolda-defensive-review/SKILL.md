---
name: yolda-defensive-review
description: Perform defensive Yolda code, configuration, access-control, and dependency review.
---

# yolda-defensive-review

Review the security checklist under docs/sources. Map controls to modules. Review role and tenant coverage, OTP/session state, private file access, payment deduplication, secrets and build dependencies. Document advisory applicability and remediation without evaluating attack payloads. Return severity, file/line, impacted component and a defensive verification criterion.
