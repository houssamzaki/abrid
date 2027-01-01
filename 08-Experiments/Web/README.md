# 08-Experiments / Web

All ABRID website and UI prototypes. Open [index.html](index.html) in a browser for a clickable directory of every site.

- `landing-page/` *(nested Git repo `houssamzaki/Abrid-landing-page`, gitignored by main repo)* — Landing page (`pages/hero.html`), French SMS legal demo (`pages/legal.html`), dark/light animated document chat (`pages/chat.html`), and loader component (`components/abrid-loader.html`), served by [RAG-Demo](../RAG-Demo/README.md). Complete Git bundle backups live in [09-Archive/Bundles/](../../09-Archive/README.md).
- [Alwayzz](alwayzz/package.json) — Bilingual River-Bend React/Vite prototype with six client-side routes. [Content and scenarios](alwayzz/src/content.js), [brand mark](alwayzz/src/components/BrandMark.jsx), and [Law 09-08 demo](alwayzz/src/components/LegalDemo.jsx). The demo presents four scripted scenarios. The live local answer endpoint is part of RAG-Demo. Run `npm ci` and `npm run build` from `alwayzz/`, or use `npm run dev` for preview.
- [brand-showcase/index.html](brand-showcase/index.html) — Static HTML/CSS River Bend + Parallel identity showcase with an [interactive palette](brand-showcase/index.html#palette).
- [loader-versions/two-element/abrid-loader.html](loader-versions/two-element/abrid-loader.html) — Two-element ABRID SVG loader prototype.
- `screenshots/` — 5 UI screenshots (`chat-mobile.png`, `chat-motion.png`, `legal-qa-320.png`, `legal-qa-390.png`, `legal-qa-1440.png`).
