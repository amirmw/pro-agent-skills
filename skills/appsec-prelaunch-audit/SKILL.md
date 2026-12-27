---
name: appsec-prelaunch-audit
description: Execute a fast, high-signal application security and HTTP/TLS posture review before pushing web apps or APIs to production.
---

# AppSec Pre-Launch Audit

Run this checklist prior to deploying any Node.js, Next.js, Python, Go, or static SPA workload to production.

## 1. Secrets, Sessions & Auth
- Grep the repo for hardcoded credentials, fallback admin keys, or committed `.env` artifacts; require explicit environment secrets in `NODE_ENV=production`.
- Compare admin/API tokens with constant-time equality (`crypto.timingSafeEqual` or `hmac.compare_digest`), hashing arbitrary-length secrets via SHA-256 first when lengths differ.
- Set `httpOnly: true`, `sameSite: 'lax'` (or `'strict'`), and `secure: process.env.NODE_ENV === 'production'` on every session cookie.

## 2. HTTP Security Headers & TLS
- Enforce all six core headers at the edge proxy (`Grade A+` baseline):
  1. `Strict-Transport-Security: max-age=31536000; includeSubDomains`
  2. `Content-Security-Policy` (avoid `unsafe-eval`; allow `'unsafe-inline'` for scripts ONLY when framework hydration strictly requires it and nonces are impractical)
  3. `X-Content-Type-Options: nosniff`
  4. `X-Frame-Options: SAMEORIGIN`
  5. `Referrer-Policy: strict-origin-when-cross-origin`
  6. `Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()`
- Block dotfiles (`/\.(?!well-known)`) and backup extensions (`\.(env|git|sql|bak|log)$`) directly in Nginx with `return 404;`.

## 3. Injection & SSRF Hygiene
- Reject external URLs without an explicit allowlist, block private/loopback/link-local/CGNAT IPs post-DNS resolution, and disable automatic redirects on server-side `fetch`.
- Validate numeric IDs, amounts, and state transitions server-side inside atomic transactions.
