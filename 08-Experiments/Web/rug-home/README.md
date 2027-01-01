# Rug system home mockup

Open `index.html` directly for the landing page preview. To index sources and ask questions, run the local API using the [Rug setup guide](../../RAG-Demo/README.md).

The page uses a light editorial SaaS style inspired by the supplied Gemini, Perplexity, ChatGPT, and Codex references. It includes a product hero, workspace preview, source-to-answer workflow cards, responsive layouts, keyboard focus states, and reduced-motion support.

## ABRID loader

`abrid-loader.css` is loaded by `index.html`, so the River Bend loader styles are available anywhere in the home page. The complete reusable SVG markup lives in `abrid-loader.html`. Copy either `.abrid-loader` block into a page section and keep its `role="status"` and `aria-label="Loading"` attributes. The animation respects `prefers-reduced-motion`.
