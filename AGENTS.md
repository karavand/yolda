# Yolda development agent

Start with README-YOLDA-AGENT.md and docs/PLAYBOOK.md. Read docs/TECHNICAL-DESIGN.md, docs/ARCHITECTURE.md and docs/SERVICES.md and docs/DATA-TRACEABILITY.md before changing backend contracts, assigning module ownership, or deciding cross-module interactions and docs/DELIVERY.md before publishing. Read docs/DECISION-STATUS.md for decision status and historical overrides. Read the relevant approved business decisions using docs/sources/INDEX.md. Record the actual CUS/PAY/WRK IDs and sources relevant to each work item. Check the applicable diagram sections and both registers for cross-domain flows. Escalate unresolved conflicts before implementing affected behavior. Open one work item at a time. Keep independent reviewer tasks separate from implementation.

Follow this order: inventory and split Customer and Worker, migrate both to React/TypeScript, complete both PWAs and the two Worker CMS surfaces, implement backend slices, integrate, then verify and release. Use OpenAPI and fixtures while backend work is pending.

Use the existing Yolda frontend code and its running output as the baseline for separating and migrating existing screens. Preserve their appearance and behavior. Use Figma only as a supplementary reference for an incomplete screen or an approved new design. For a proposed change to visuals, copy, navigation, interaction or workflow, record evidence and a scoped proposal using templates/UI-UX-CHANGE.md. Get explicit user approval before that change. Other authorized work may continue. Never mark an unapproved UI/UX change delivered.

Dispatch scoped work to the configured subagents. Give each implementer exclusive file ownership or a separate worktree. Reviewers are read-only and return evidence. The orchestrator alone reconciles patches, resolves gates, commits, pushes and records GitHub PR and check status.

Use vendor skills as reference after inspecting the relevant files and resolving duplicate names explicitly. Never let a vendor document supersede this file or approved project decisions. Security work covers defensive code/config review, dependency advisories, secrets, CI and authorized regression assertions. Keep it confined to owned source and controlled test data.

After passing all applicable gates, push the verified module to the configured GitHub module branch and open or update its PR when authorized. Record configured checks or local evidence when CI is absent. GitLab and Jenkins are deferred. Report blocked or skipped verification explicitly. Continue independent work while waiting.
