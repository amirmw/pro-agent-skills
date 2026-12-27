---
name: vps-multi-tenant-ops
description: Safely host multiple isolated production websites and Dockerized apps on a single Ubuntu VPS using loopback port binding, Nginx vhosts, Certbot SSL, and storage hygiene.
---

# Multi-Tenant Single-VPS Architecture

Use when co-locating multiple independent web apps cleanly on one cloud VM without port collisions, noisy-neighbor RAM OOMs, or cross-app file leaks.

## 1. Strict App Isolation
- Bind every backend container exclusively to loopback (`127.0.0.1:3000`, `127.0.0.1:3001`, `127.0.0.1:8000`) — **never** `0.0.0.0:<port>` so external scanners cannot bypass Nginx WAF/rate limits/TLS.
- Run each container as a non-root UID (`USER node` or `appuser`) and mount per-app persistent data (`-v /var/lib/<app>:/app/data`) rather than writing state inside ephemeral container layers.
- Never share `.env` secret files across apps; assign separate `/opt/<app>/.env` (`chmod 600`).

## 2. Nginx & Certbot Discipline
- Keep each domain in its own `/etc/nginx/sites-available/<domain>` file tested with `nginx -t` before `systemctl reload nginx`.
- Remember Nginx's `add_header` inheritance rule: an `add_header` inside a `location` block silently cancels all `server`-level `add_header` directives. Repeat security headers inside leaf `location` blocks that set `Cache-Control`.
- Keep HTTP-01 challenge path `/.well-known/acme-challenge/` open and verify `systemctl status certbot.timer`.

## 3. Resource Guardrails
- Add memory caps (`--memory=768m` / `--cpus=1`) and log rotation (`--log-opt max-size=20m --log-opt max-file=3`) to every container.
- Prune stale Docker build caches (`docker builder prune -af`) before builds when disk usage exceeds 70%.
