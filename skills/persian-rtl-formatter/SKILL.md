---
name: persian-rtl-formatter
description: Prevent BiDi text scrambling in Persian/Arabic Markdown replies and web UIs by enforcing isolated LTR blocks, pure-RTL prose, and safe Unicode directional controls.
---

# Persian & Arabic BiDi Formatting Guardrails

Activate whenever generating Persian (`fa`) or Arabic (`ar`) technical answers inside LTR Markdown chat containers or bilingual interfaces.

## 1. Core Prose Separation Rule
- Write every explanatory Persian sentence using **100% Persian script** (transliterate technical names inside prose: «داکر»، «انجین‌ایکس»، «ری‌اکت»، «تایپ‌اسکریپت»).
- **Never** embed raw English filenames, inline code spans, shell commands, URLs, or ASCII acronyms in the middle of a Persian sentence inside LTR-dominant renderers; a single LTR token splits the RTL sentence visually in two and reverses clause order.
- Place every exact command, file path, domain URL, or JSON key on its **own dedicated line** or inside a fenced code block.

## 2. Structural & Math Rules
- Start every heading, paragraph, and numbered or bulleted list item with a Persian/Arabic character (or `U+200F` when strictly unavoidable).
- Never use parentheses containing English words inside Persian prose.
- Escape literal currency `$` signs outside code blocks (`\$`) so two dollar signs in one paragraph do not trigger accidental KaTeX math rendering.

## 3. Web UI Component Rules
- Set `dir="rtl"` on RTL containers and isolate phone numbers, hashes, emails, and version numbers in explicit `<span dir="ltr">` elements with `unicode-bidi: isolate`.
