---
name: api-abuse-defense
description: Protect public forms, login routes, OTP flows, and webhooks against credential stuffing, spam bots, replay attacks, and race conditions.
---

# API Abuse & Brute-Force Defense

Apply to authentication endpoints, OTP verification routes, payment callbacks, and public contact/lead APIs.

## 1. Rate Limiting & Account Lockouts
- Enforce sliding-window throttling by both IP + target identifier (`mobile`, `email`) on `/login`, `/otp/send`, and `/otp/verify`.
- Use uniform error responses on auth failures (`"Invalid credentials"`) and return identical timing paths so attackers cannot enumerate valid accounts.

## 2. Webhook & Financial Integrity
- Verify webhook signatures using HMAC-SHA256 over the raw request body with constant-time comparison and enforce a strict timestamp tolerance (`<= 300s`) to prevent replays.
- Require idempotency keys and database-level unique constraints on ledger/order settlements to prevent double-spend concurrency races.

## 3. Silent Bot Filtering on Public Forms
- Pair client honeypot fields (`aria-hidden`, zero layout impact) with server-side length/type checks instead of degrading human UX with heavy friction on simple lead forms.
