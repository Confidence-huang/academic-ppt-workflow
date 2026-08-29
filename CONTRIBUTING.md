# Contributing

- Keep route selection, artifact generation, native acceptance, QA, repair, and delivery as separate responsibilities.
- Use synthetic fixtures for tests; do not commit private decks, credentials, commercial assets, fonts, or rendered acceptance bundles.
- Run `uv sync`, the unit tests, the route smoke, and the shared public-repository scan before a release.
- Keep comments and names HOP-friendly: explain business decisions, data sources, and downstream effects in the code.
- Report any unrun native Office gate as `NOT_RUN` or `BLOCKED`; never turn it into a green check by inference.
