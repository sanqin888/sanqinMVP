# Active compatibility register

Machine-readable source:
`docs/architecture/active-compatibility-register.json`. Repository-wide modularization closeout base:
`origin/dev@1b18fb00` (2026-09-19). The register intentionally remains non-empty because provider/payment cutovers and explicitly bounded post-modularization expand-contract work are tracked independently of the closed modularization program.

Operational fallback (retry, provider timeout recovery, email-to-SMS fallback, and
safe default values unrelated to an old version) is not compatibility debt.

## Active / guarded compatibility

| compat_id | State | Old → new | Exit gate | Deadline |
|---|---|---|---|---|
| `runtime.legacy-startup-race-state.v1` | active exact historical read / installation pending | operator-reconciled 2026-10-10 active record → same sole Runtime/Ops state read by installer and rollback review; no new writer | canonical state observed after separately approved release, review all supported historical restore material, separate contraction approval | after verified release and recovery support review; no forced removal |
| `accounting.provider-correction-structural-v2.v1` | active read expansion / v2 POST gated | persisted Provider correction v1 source-line authority → v2 effective line ID + explicit immutable source/evidence provenance | v1/v2 typed hash and reader parity; SC-D safe editor; controlled Fantuan 10→12 DELTA and Analytics parity; separately authorized v1 retirement | After production-controlled repair and consumer evidence; no forced removal |
| `payments.sandbox-r2-recovery-to-pem.v1` | active Sandbox coexistence / retire later | R2 504-only manual endpoint → PEM case/approval/execution audit using same Payments CAS and Checkout/Benefits owner recovery | exact 504 checkpoint parity, audited ALL_ATTEMPTS_FAILED Case acceptance, migration and isolated Compact acceptance, zero old endpoint consumers | after PEM Sandbox acceptance and explicit contraction approval |
| `payments.pos-card-legacy.v1` | active / pre-production | direct paid Order → Unified Payment Core + Terminal + finalize | POS ↔ Clover realtime/recovery complete; real-device acceptance; canonical charged-total/surcharge/tip + reversal authority complete; durable Accounting payment-fact cutover deliberately recorded; one settlement cycle reconciled; pre-cutover Accounting facts resolved; clean production stability window; legacy calls zero | Phase J cleanup after Terminal synchronization/cutover stability |
| `payments.web-checkout-v1.v1` | guarded production | CheckoutIntent/Clover v1 Web path → Unified Payment Core + v3 truth | Test App/device acceptance complete; App installed/OAuth-authorized on operating production merchant; fresh production-merchant correlation audit passes; Web cutover accepted; one settlement cycle reconciled; old calls zero before compatibility deletion | Deferred until production-merchant Unified authorization and accepted cutover |
| `accounting.clover-fee-reclassification-bridge.v1` | active legacy-history bridge | specialized Clover Pending reclassification Journal → ordered baseline before common Provider Correction Case | inventory all legacy source facts; strict posting-vector parity; controlled later common correction where required; no supported flow still needs bridge read | Remove only after Correction-E production inventory + controlled legacy-Clover verification |

The payment entries are no longer governed by a whole-context freeze. The POS
Clover Terminal path is pre-production and may be structurally modularized before
Clover real-device access is restored, provided the live Web Ecommerce path and
production payment facts are unchanged. `PosCardPaymentFeatureConfig` and
`POS_CLOVER_TERMINAL_PAYMENT_ENABLED` are part of `payments.pos-card-legacy.v1`
cutover infrastructure only while legacy direct-paid CARD and the Unified Payment Core
Terminal path coexist. They must not be promoted into a permanent POS public feature
policy or moved into Payments merely to make the direct-import graph numerically smaller.
The target POS CARD architecture has no route-choice policy: after Terminal realtime
synchronization/recovery, real-device acceptance and the production stability gate pass,
legacy path + flag/config + route-choice branches + legacy refund compatibility are
contracted together in Phase J.

Accounting reuses this same compatibility meaning during the transition. For legacy in-store CARD changes, immutable Orders adjustment/reversal facts may act as explicitly labeled legacy/order-declared settlement authority when no Payments reversal fact exists; Terminal/Unified CARD changes remain strict and require Payments-owned reversal evidence. This is not a second route-choice boolean and does not turn `PosCardPaymentFeatureConfig` into a durable public policy.

New in-store CARD SALE facts freeze additive Orders-owned `posCardExecutionEvidence=LEGACY_DIRECT_PAID|UNIFIED_PAYMENT_CORE` from the existing persisted payment-breakdown shape. Accounting uses that immutable provenance first. Older SALE facts that predate the field are resolved from existing owner facts: a canonical Payments CARD SALE fact proves Unified/strict handling; no Payments CARD SALE fact means the legacy direct-paid route under this registered compatibility. This provenance does not replace the separate durable Accounting `providerPaymentFactCutoverAt`: the POS rollout flag remains route-choice infrastructure, while the persisted cutover is provider-wide, becomes the one-way financial-history boundary and must not move backward on a later flag cutback. At/after that durable boundary, missing canonical Payments facts fail closed into reconciliation rather than falling back to Order CARD or Closeout guessing. E3 source hardening is merged through PR #2566 / `e7e80f75` with CI #6481 green; it requires both POS Terminal and Web Ecommerce canonical-fact acceptance timestamps at/before any proposed cutover, records those timestamps in the Accounting audit log and keeps the production caller set at zero while Web remains legacy. Legacy/order-declared compatibility relaxes refund/negative settlement evidence only; CARD collection/additional charge stays strict. Phase J exit additionally requires provider-proven charged total, surcharge and tip authority (plus matching reversal facts), deliberate durable cutover recording, resolved pre-cutover Accounting facts and zero legacy invocation before the legacy compatibility and routes are removed together. Slice E1 source plus the additive nullable `tipCents` migration are now on dev with CI #6448 green. Slice E2 is merged and extends the same provider authority through managed refund/void: refunded tip is independently proven and published as nullable `tipRefundCents`, while webhook evidence remains null when it cannot prove tip. The durable cutover remains unset; production Web Ecommerce remains frozen.

Correction-E1 registers `accounting.clover-fee-reclassification-bridge.v1` as a read-only
Accounting historical compatibility, not a dual-writer. A legacy specialized Clover adjustment may
precede a later common Provider correction only when its source identity and deterministic payload
hash are intact and `original Provider Journal + specialized adjustment` has the exact same posting
vector as the current Provider-policy rebuild. Multiple, malformed, tampered or non-reconciling
specialized Journals fail closed. Once any common Provider correction is POSTED, the legacy
specialized writer remains blocked by `POSTED_COMMON_CORRECTION_EXISTS`; no historical Journal is
rewritten or backfilled into a synthetic Case. The bridge is retired only through a dedicated
Correction-E contraction after production inventory/parity and controlled legacy-Clover verification
prove that no supported workflow still requires the historical baseline read.

The Web Clover path is now explicitly frozen by the 2026-09-09 operator decision while it
continues processing production payments. Do not modify Web `/v1/charges` execution,
CARD/Apple Pay/Google Pay tokenization, 3DS/session/pricing-token/contact-verification,
Web paid-Order creation, Web external-payment refund, production webhook merchant scope,
or persisted Web payment/surcharge facts merely to advance modularization. Resume Web
Unified Payment work only after Test App/device acceptance completes and the App is
installed/OAuth-authorized on the operating production Clover merchant; then run a fresh
production-merchant readiness/correlation audit before any v3 shadow comparison or
traffic authority change. Traffic cutover, compatibility deletion and settlement-based
exit criteria remain separately gated after that point. Non-payment bounded-context work
may proceed without reopening this compatibility seam.

`accounting.order-revenue-journal-cutover.v1` is closed. B2B removed the provisional
`order-accrual` route/writer before exposing canonical replay, so simultaneous old/new
Revenue posting was never available in the deployed cutover state. Production verification
on 2026-09-13 used a fresh plan for `2026-06-01` through `2026-09-13` exclusive at
`4750_Yonge_Street`: 1215 candidates, 1210 READY, five `POST_SALE_MUTATION` blocks,
zero parity delta, and balanced debit/credit of 2,163,201 cents. The first replay created
exactly 1210 Journal entries / 3864 lines / 1210 audit rows, with zero mutation SALE rows
and zero retired `AUTO_ORDER*` rows. A second identical replay left every count and amount
unchanged, proving idempotent convergence. Canonical Journal is now the sole Revenue
automation writer; recovery is forward/idempotent only, and the five blocked mutation
Orders remain 5D-C scope.

## Closed history

| compat_id | Closed by | Result |
|---|---|---|
| `catalog.store-menu-ownership.v1` | PR #2607 / #2608 / #2610 / #2616 + migrations `20260929235417_post_mod_catalog_store_menu_ownership_foundation` and `20260930162009_post_mod_catalog_store_menu_not_null_contraction`; production verification 2026-09-30 | Catalog Store ownership is permanent: MenuCategory and MenuOptionGroupTemplate are physically NOT NULL Store roots, descendants inherit Store ownership, cross-Store bindings/components are zero, current production ownership remains 7 Category + 23 Option Group Template roots under `4750_Yonge_Street`, CI #6647 replayed the committed migration chain successfully, and post-deploy API/Web/Uber worker logs showed no errors. The temporary nullable compatibility marker is removed; do not reintroduce global/shared-menu ownership semantics. |
| `accounting.expense-split-ownership.v1` | PR #2456 / `1cd8ee92` + migration `20260922041449_post_mod_accounting_b1c2_drop_legacy_accounting_transaction` at `24e99b40`; production verification 2026-09-22 | Legacy `AccountingTransaction` Expense persistence and `AccountingSourceType` are physically removed; both legacy comparison routes are unregistered. Post-migration Expense `expense_v618ly4fflr6jzyvgeiz3e16` persisted one ExpenseSplit, one complete 3287-cent primary-bank allocation and balanced canonical Journal `journal_cd4frymqkjt7cm0qvld773xu` with debit=credit=3287, while API logs remained free of retired-table/Prisma relation errors. B2 Canonical Sales Analytics is unblocked for readiness audit. |
| `accounting.order-revenue-journal-cutover.v1` | PR #2313 / `72395609`; production verification 2026-09-13 | Legacy `order-accrual` is unavailable and canonical Journal is the sole Revenue automation writer. Fresh production plan `83f242b85a4f85b48db9803454ba9a14b023c2f574678806e03e71983c86c258` yielded 1215 candidates / 1210 READY / five mutation-only blocks with zero parity delta and balanced 2,163,201-cent debit/credit. First replay persisted 1210 Journal entries / 3864 lines / 1210 audit rows with 1210 distinct source facts/idempotency keys, zero mutation SALE rows and zero retired `AUTO_ORDER*` rows; an identical second replay left all counts and amounts unchanged. The five mutations remain 5D-C scope. |
| `pos-connectivity.read-model-shadow.v1` | PR #2258 / `d1c7d7b3`; final PR head `09ddc06c`, CI #5408 green | Pre-cutover evidence completed through PR #2254 / `8abf3162` and PR #2256 / `ee727ef2`, including ONLINE parity, UNKNOWN/OFFLINE provider unavailability, recovery and clean projection/shadow logs. Slice 5B then removed Uber direct `PosDevice` + old connectivity-helper reads and all shadow compatibility, made `PosConnectivityReadModel` authoritative through the required External Channels query port, moved the helper into POS ownership and removed the active compatibility entry. |
| `brand-store.default-store-identity.v1` | PR #2119 / `7110dd46`, PR #2122 / `53688897`, PR #2124 / `0917f66c`; PR #2272 / `fb6f3bb8` | Explicit `storeStableId` owns Brand/Store, Admin, POS/Orders and Uber SanQ-store context; internal Store DB IDs and provider Uber Store IDs remain distinct. Phase 2 removed the eight Uber Prisma `storeId` defaults and production verification proved new canonical writes. Phase 8 Slice 8.5 removed the remaining Test Store provider-ID OpsTicket read/retry/dedup aliases and the menu-availability provider-ID alias; PR/merged-head CI passed and post-deploy Operations, pause/resume and item availability verification remained canonical with no new provider-UUID-scoped ticket. It includes no data-cleanup migration: all current Uber records remain test data and are retained until Uber Production Verification passes, then the complete test dataset will be removed through a separately reviewed cleanup. Provider wire compatibility remains separately protected. |
| `web.api-envelope-direct-payload.v1` | Checkout canonical Web API transport contraction | Checkout OTP request/verify, membership summary, address list/create, and coupon list now use `apiFetch`; all 6 Checkout browser direct fetches, page-local envelope/direct-payload readers, and the Checkout architecture allowance were removed |
| `pos-device.admin-db-id.v1` | Store Operations/POS Admin DB-ID contraction | Admin create/list/reset/status/delete now require `storeStableId`/`deviceStableId`; no-query aliases, inbound Store/device DB UUID resolvers, `POS_DEVICE_ADMIN_COMPATIBILITY`, and `STORE_LEGACY_DB_ID_RESOLVER` were removed after canonical production traffic and zero compatibility-log usage were verified |
| `brand-store.business-config.v1` | PR #2099 + PR #2101 / `277a5276` | BusinessConfig application mirror, Prisma model, physical table, sync trigger/function were removed; post-deploy Admin persisted exchange rate 5.2, POS pause/resume and Uber store-status sync succeeded, canonical rows remained healthy, and error scans were clean |
| `orders.order-item-components.v1` | PR #2004 / `b8413cd7` | Production dry-run found zero actionable rows; planner/CLI and legacy read reconstruction were removed |

The earlier requirement to retain Uber Test Store/sandbox identity compatibility is
superseded by Phase 8 Slice 8.5. A 2026-09-10 read-only inventory found exactly 15
open `STORE_STATUS_SYNC` OpsTickets scoped by the known Test Store provider UUID and
one historical `UberReconciliationReport.storeId='default'`; current canonical Uber
configuration/report/ticket writes use `4750_Yonge_Street`. PR #2272 / `fb6f3bb8`
removed the read/retry/dedup aliases that kept those identities alive; CI #5467/#5468
passed, and post-deploy Operations/Reconciliation, pause/resume and item-availability
verification remained canonical with no new provider-UUID-scoped OpsTicket. Slice 8.5
intentionally includes no data-cleanup migration. All current Uber integration records are treated as
test data and remain untouched until Uber Production Verification passes; then the
complete accumulated test dataset will be re-inventoried and removed through a separate
reviewed cleanup. Provider state needed for Production initialization must be identified
at that cleanup rather than deleted indiscriminately before verification.

## Candidate review queue

No unresolved candidate remains after Phase 5 Slice 0. The former EventEmitter-alias
versus durable-outbox candidate was audited on 2026-09-05: repository consumers and
side effects show no current source path that deliberately fans one successful
preparation transition through both mechanisms, so no compatibility ID is required.
The deprecated private `OrderEventsBus` accepted/prep naming remains an ordinary
future atomic cleanup candidate rather than active compatibility debt. Detailed
evidence is recorded in `docs/archive/architecture/phase-5-commerce-orders-fulfillment.md`.

The former Next rewrite versus `app/api/[...path]` proxy overlap was resolved in
PR #2020 by making the App Router BFF the single regular JSON API entry.

Every new non-atomic compatibility path must add a unique `compat_id`, all
required lifecycle fields in the JSON register, and an `@compat <compat_id>`
annotation at the code path. The scanner rejects an annotation that is absent
from the register.

## 已归档关闭证据的路径

第三批只将已关闭工作包的证据指向 [归档索引](../archive/README.md) 下的同字节副本；JSON 与本视图同步维护。所有 compat_id、active/closed 状态、owner、退出条件和证据含义不变，历史迁移与生产事实不改写。
