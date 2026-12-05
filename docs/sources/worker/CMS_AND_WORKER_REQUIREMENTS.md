# CMS / PWA Worker — Agreed Business Scope v0.4

## New UI inventory (owner confirmed)

### Worker PWA
- Login with mobile precheck + OTP; single role direct routing, multiple roles selection popup.
- Shared header: notifications, active role and role switcher only when multiple roles.
- Identity administration: worker onboarding, uploads, bank account ownership, personal exception rights, delegated administrators, scopes, 5-second revocation visibility.
- Operator console: FIFO + round robin by active operator, CMS alternate per-service lines, call status, seller confirmation, substitute requests, parcel destination communication, escalation.
- Multi-branch merchant: group dashboard + branch-scoped dashboards. Pending order is visible immediately in merchant panel with clearly unconfirmed state. Owner may view only own branches.
- Pharmacy: **one shared pharmacy account**; authorized confirm/reject of prescription item per line, record actor + audit; operator cannot approve prescription. Role rights govern view; only superadmin can download original image.
- Restaurant: 2D builder and upload, 3D asset managed by Yolda team with restaurant signoff, hold per table, reservation conflicts and waitlist, changes/no-show, 2D/3D check-in.
- Grocery: merchant-owned catalog, units/weights and price, supplier unavailable flows, per-branch inventory.
- Courier: ready, last mission, enough for today; no reject; assignment ranking configurable; multi-stop route, order stop pickup stamps, delivery OTP, masked calls, POS self-report, recipient timeout/return, salary view.

### Technical CMS
- Full page/component editor for both PWAs: template selection, drag-order, section clone, built-in blocks, approved custom compositions, independent rights per page/section.
- Publication workflow: draft → test/validation → bilingual completeness → preview → approver → scheduled publish → rollback, with full audit.
- Local zones: radial and polygon geofencing, exclusions; per-city and per-service settings.
- Customer discovery: popularity default 60/40, search factors, near-me, distance warnings.
- Product-option template management (WRK-096): Technical CMS owns field/option group schema and validated price/value limits; merchants configure permitted values and prices for their own products only.
- Loyalty, referral, VIP and ratings/moderation are versioned and permission-scoped. AI ranking weights, merchant priorities and paid campaigns are **superadmin-only** (WRK-100) even for a technical CMS operator. Sponsored promotion transparency remains a compliance check.
- Operator queue: Round Robin and service-line modes; limits, timeout and escalation.
- Templates for SMS and notification with separate RBAC.
- Courier assignment: distance, rating, seniority and deliveries weighting CMS.

### Financial CMS
- **Two independent configurable models:** (A) end-user shipping charges and (B) remuneration payable to courier; at launch model B is fixed salary.
- Rule scope selection: entire platform / city / service / seller / branch / contract / order type / date.
- Safe math: selectable allowlisted variables, per-term formula, arithmetic expression, calculation preview, bounds and rounding rules, versioning and audit.
- User fee variables: distance, expected duration, traffic, stops, waiting, pickup complexity, type, weight, insurance, change of destination, return trip.
- Courier remuneration: fixed salary first; future per-mission, combined, performance bonus, deductions, settlement schedule.
- Merchant and restaurant commission: seller-defined reservation price within management limits, platform share derived from configured rule.
- Refunds/wallet, POS reconciliation, per-counterparty settlement schedule and financial approvals.
- Insurance parameter placeholders; no active insurance product until contract terms are defined.
- Publishing/adjusting high-risk financial settings: two-person approval per WRK-133.

### Accounting and administration
- Accountant and financial manager separate roles; can be simultaneously assigned to one worker. Accountant proposes changes; finance manager approves and executes them.
- Audit-ready account book, parent/suborder linkage, late payment review, reconciliation and settlement retry.
- Global manager: drill-down metrics, all roles and permissions, support routing, emergency operation, retention policy subject to applicable constraints.

## Cross panel visibility
- Order operator sees, for **assigned orders only**, customer-visible item prices, delivery fee, repricing differences, customer refunds and amounts due. It cannot view Yolda-wide revenue, platform margin, seller commission, or financial rule internals (WRK-029).
- Store sees only its suborder and configurable customer/order fields.
- Pharmacy approves its own prescriptions; no access to unrelated pharmacies.
- Courier accesses only assigned missions.
- Technical/financial operators see only permitted CMS options; permissions enforced by backend as well as frontend.

## New logical data entities (not prescriptive physical databases)
WorkerAccount, WorkerDocument, BankAccountVerification, Role, Permission, RolePermission, RoleAssignment, PermissionOverride, ScopeGrant, AuthSession, StaffAuditEvent, MerchantGroup, MerchantBranch, BranchOperatorAccess, MerchantOrderView, MerchantPriceHistory, OperatorShift, OperatorQueuePolicy, OperatorAssignment, OperatorCallAttempt, Escalation, ReservationLayout, ReservationTable, ReservationHold, ReservationChange, PharmacyVerification, PrescriptionAccessLog, CourierAvailability, MissionRoute, MissionStop, PickupProof, DeliveryCode, POSDeclaration, ReconciliationCase, CourierCompensationRule, CustomerDeliveryFeeRule, FinancialRuleScope, FinancialRuleVersion, RulePublication, CMSPage, CMSBlock, CustomBlockValidation, CMSLocale, ContentRelease, ZoneGeometry, RatingAdjustment, LoyaltyRuleVersion, EmergencyOverride, SupportCase, AuditLog.

## Newly closed role and service policy

- WRK-012: only the selected active role grants rights; an explicit scoped person-specific `DENY` wins over `ALLOW`. Unimplemented permission keys never grant API access.
- WRK-128: disabling city/service stops **new orders** at the authoritative server boundary while existing orders continue to their ordinary completion; emergency/manual overrides require separate authorization and audit.
- WRK-096: seller maintains only allowed product values and pricing under the validated central schema, consistent with independent store catalogs (WRK-067/073).
- WRK-100: superadmin alone adjusts and publishes AI ranking and commercial campaign controls, regardless of broad technical CMS editing permissions.
