# Compatibility and licensing

This workflow is an orchestration contract, not a bundle of Office or specialist implementations.

- A compatible presentation-generation capability is required to create a deck.
- Structured-page and image-reconstruction capabilities are optional external dependencies.
- Microsoft PowerPoint is required for the native acceptance gate and is licensed separately.
- Academic Workstation supplies shared PDF, visual, evidence, status, and recovery interfaces.
- System fonts, Office templates, commercial assets, and user-supplied images are not redistributed.

The preferred PowerPoint fixed-format export can have a COM parameter-binding compatibility issue
on some Office builds. A native `SaveAs(PDF)` fallback is acceptable only when the warning is
preserved and the resulting PDF passes the full shared QA chain.
