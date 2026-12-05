---
name: yolda-domain-contracts
description: Implement Yolda Django service modules and their OpenAPI, event and data contracts.
---

# yolda-domain-contracts

Read docs/SERVICES.md and the applicable source decisions. Identify canonical data, input validation, authorization, unique constraints, event consumers and retries. Use service-owned transaction boundaries, idempotency and an outbox when applicable. Test concurrent writes on PostgreSQL. Record unresolved rules before opening implementation of the affected behavior.
