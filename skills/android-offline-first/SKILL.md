---
name: android-offline-first
description: Build resilient native Android apps in Kotlin with Room local persistence, WorkManager background sync queues, idempotent API writes, and EncryptedSharedPreferences.
---

# Android Offline-First Architecture

Use when building mission-critical native Android apps (field sales, POS, inventory, hospitality) that must stay responsive during spotty cellular connectivity.

## 1. Single Source of Truth (SSOT)
- Drive all UI screens exclusively from local `Room` `Flow<T>` queries — never couple screen state directly to transient Retrofit responses.
- Persist user mutations to a local outbox table (`sync_status = PENDING`, `client_mutation_id = UUIDv4`) immediately for zero-latency UI feedback.

## 2. Deterministic Sync & Conflict Handling
- Flush outbox queues via `WorkManager` (`ExistingWorkPolicy.KEEP`, `NetworkType.CONNECTED`, exponential backoff).
- Include `client_mutation_id` idempotency keys on every server POST/PATCH so flaky retries never double-bill orders or duplicate ledger rows.

## 3. Mobile Device Hardening
- Store session tokens only in Android Keystore-backed `EncryptedSharedPreferences` (never plaintext `SharedPreferences` or SQLite).
- Pin TLS certificates cleanly where enterprise threat models require it, disable `android:allowBackup="true"` on sensitive apps, and strip verbose logs in release ProGuard/R8 builds.
