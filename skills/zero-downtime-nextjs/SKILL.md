---
name: zero-downtime-nextjs
description: Package Next.js App Router applications cleanly in Alpine Docker containers with non-root permissions, persistent volumes, CSP hydration compatibility, and secure production cookies.
---

# Zero-Downtime Next.js Production Packaging

Apply when shipping Next.js full-stack applications behind Nginx into containerized Linux hosts.

## 1. Lean Multi-Stage Dockerfile
- Pin `node:20-alpine`, build in a dedicated stage, copy only runtime dependencies/artifacts, and set `chown -R node:node` before switching to `USER node`.
- Store SQLite/JSON/upload state strictly under a mounted volume (e.g. `/app/data`) rather than inside the image layer.
- Include `.dockerignore` excluding `.git`, `node_modules`, `.next`, `.env*`, and local backups so secrets never enter the build context.

## 2. CSP & Hydration Compatibility
- Next.js App Router emits inline RSC hydration scripts; enforce strong `default-src 'self'`, `object-src 'none'`, `base-uri 'self'`, and allow `'unsafe-inline'` for `script-src` only when dynamic nonces are absent, plus `blob:`/`data:` for client-side canvas/QR SVG previews.
- Always pair `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options: nosniff`, and `Strict-Transport-Security`.

## 3. Production Cookie & Proxy Headers
- Forward `X-Forwarded-Proto` and `X-Forwarded-For` from Nginx to Next.js so auth routes recognize HTTPS termination, and tie cookie `secure` strictly to `process.env.NODE_ENV === "production"`.
