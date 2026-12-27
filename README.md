# Pro Agent Skills

[![CI](https://github.com/amirmw/pro-agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/amirmw/pro-agent-skills/actions/workflows/ci.yml)
![Skills Count](https://img.shields.io/badge/Skills-12%20Verified-C6A87D?style=flat-square)
![Agent Standard](https://img.shields.io/badge/Format-SKILL.md-1F3A5F?style=flat-square)
![License: MIT](https://img.shields.io/badge/License-MIT-2E8B57?style=flat-square)

**12 original, production-tested `SKILL.md` modules & zero-dependency multi-agent installer CLI** for **Google Antigravity**, **Claude Code**, **Codex CLI**, **Gemini CLI**, and `.agents/skills` workflows — authored by [Amirhossein Shirmohammadi](https://amirhosseinshirmohammadi.ir).

Every skill follows the open progressive-disclosure `SKILL.md` specification with concrete guardrails forged from real production engineering across **offline LLMs**, **network security**, **legacy reverse engineering**, **multi-tenant VPS ops**, **native Android offline-first apps**, and **bilingual RTL/BiDi safety**.

---

## Included Skills (`12`)

| Skill | Focus Area | Ideal When You Need To |
| :--- | :--- | :--- |
| `offline-llm-architect` | Offline & Local AI | Size GGUF models + KV cache, tune Ollama `Modelfile`, lock down `:11434` |
| `persian-rtl-formatter` | RTL & BiDi Engineering | Stop LTR chat/Markdown renderers from scrambling Persian & Arabic text |
| `appsec-prelaunch-audit` | Application Security | Enforce CSP/HSTS, cookie flags, `timingSafeEqual`, SSRF & dotfile blocking |
| `vps-multi-tenant-ops` | Single-VPS DevSecOps | Isolate multiple Docker/Next.js apps on one Ubuntu VM safely |
| `cleanroom-reverse-eng` | Legacy Modernization | Build golden-parity harnesses before rewriting legacy binaries in Go/Rust/TS |
| `prompt-injection-shield` | Agent Security | Defend tool-calling agents from indirect HTML/email prompt injections |
| `zero-downtime-nextjs` | Next.js Production | Harden non-root Alpine Dockerfiles, persistent volumes, & RSC CSP headers |
| `android-offline-first` | Native Android (Kotlin) | Design Room SSOT, idempotent WorkManager queues & Keystore crypto |
| `saas-freemium-growth` | Product-Led SaaS | Turn 60-second self-serve wedges (QR/audits) into high-LTV ERP platforms |
| `api-abuse-defense` | Backend Hardening | Stop OTP brute-force, webhook replay attacks, and double-spend races |
| `seo-bilingual-schema` | Technical SEO | Build connected RTL+LTR JSON-LD `Person` / `Organization` entity graphs |
| `high-craft-ui-polish` | Editorial UI Design | Fix portrait header overlap with blurred headroom & geometric SVG masks |

---

## Quick Install

```bash
git clone https://github.com/amirmw/pro-agent-skills.git
cd pro-agent-skills

# List all 12 skills
python skillsctl.py list

# Validate frontmatter integrity
python skillsctl.py validate

# Install all skills into Antigravity (~/.gemini/antigravity/skills) or .agents (~/.agents/skills)
python skillsctl.py install --target antigravity
python skillsctl.py install --target agents

# Or install only specific skills into Claude Code / Codex / custom folder
python skillsctl.py install --target claude --skill offline-llm-architect appsec-prelaunch-audit
python skillsctl.py install --dir ./.agents/skills --skill all
```

---

## Testing

```bash
python -m unittest discover -s tests -v
```

## Author

**Amirhossein Shirmohammadi (`امیرحسین شیرمحمدی`)**  
Website: [amirhosseinshirmohammadi.ir](https://amirhosseinshirmohammadi.ir) · GitHub: [@amirmw](https://github.com/amirmw) · LinkedIn: [amirhossein-shirmohammadi](https://www.linkedin.com/in/amirhossein-shirmohammadi/)
