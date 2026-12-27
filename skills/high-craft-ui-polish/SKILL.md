---
name: high-craft-ui-polish
description: Architectural frontend polish rules covering safe portrait headroom below transparent headers, contrast discipline, responsive focal points, and cohesive multi-surface palettes.
---

# High-Craft Editorial UI Polish

Use when designing executive portfolios, SaaS landing pages, or flagship showcases that rely on photography, fixed transparent headers, and dark/warm-neutral typography.

## 1. Header Safe-Zone for Hero Portraits
- Never let a fixed transparent header or decorative horizontal hairline bisect the subject's eyes, glasses, or forehead on mobile (`390px`) or desktop (`1440px`).
- Either keep generous empty sky/ceiling in the source asset OR frame the sharp portrait below the header hairline (`top-[98px] md:top-[122px]`) backed by a continuously mirrored/feathered ambient blur extension.
- Tune responsive `object-position` per viewport when subjects sit off-center (`object-[72%_top] md:object-top` for right-weighted portraits on narrow phones).

## 2. Geometric Portrait Masks
- Calibrate custom SVG `<clipPath>` rings/panes (`rx`, `cx`, `cy`, `r`) so no seam line cuts directly across eyebrows or pupils.

## 3. Restraint & Contrast
- Establish clear typographic rhythm, consistent corner radii, and clean visual breathing room instead of cramming raw badges or borders over photography.
