# Academic PPT Workflow

> A natural-language workflow for producing, repairing, and validating editable PowerPoint presentations.

The shortest supported request is:

```text
帮我做 PPT，按标准流程。
```

For a paper-derived deck:

```text
把这篇论文做成答辩 PPT，按标准流程。
```

The user does not need to name an implementation. The workflow owns routing and acceptance
contracts; compatible presentation generation, specialist page builders, Microsoft PowerPoint,
and shared QA infrastructure remain separate dependencies.

## Why this exists

PPTX generation is not the same as a deliverable acceptance. A reliable run must preserve the
requested target, keep editable structure where the format supports it, inspect the native file,
render every page, and repair a real defect before delivery.

## Workflow

```mermaid
flowchart TD
    A[User request] --> B[PPT workflow route]
    B --> C[Presentation main trunk]
    C --> D{Page shape}
    D -->|ordinary content| E[Regular editable slide]
    D -->|data, chart, table, SVG, complex structure| F[Optional structured-page dependency]
    D -->|raster or reference image| G[Optional image-reconstruction dependency]
    E --> H[Editable PPTX]
    F --> H
    G --> H
    H --> I[Native PowerPoint round-trip]
    I --> J[Shared PDF and visual QA]
    J --> K{Real issue?}
    K -->|yes| L[Repair source or PPTX]
    L --> I
    K -->|no| M[Evidence and delivery]
```

## Automatic routing

`scripts/route_ppt_workflow.py` classifies the input manifest rather than asking the user to
choose an internal implementation:

| Input shape | Route |
| --- | --- |
| prose, outline, or ordinary content | Presentation-compatible main trunk |
| data, chart, table, SVG, or complex connected structure | Main trunk plus optional structured-page dependency |
| raster screenshot, flattened page, or reference image | Main trunk plus optional image-reconstruction dependency |
| every final `.pptx` | Native PowerPoint gate and shared PDF/visual QA |

The main trunk remains the deck assembly owner. Conditional dependencies own only the pages that
need them. The route record is evidence of a decision, not proof that later gates passed.

## Acceptance contract

1. Record the exact natural-language entry and source manifest.
2. Generate an editable PPTX while preserving native charts, tables, text, and shapes where possible.
3. Open, save, close, reopen, and read back the PPTX in an isolated compatible Windows PowerPoint instance.
4. Export or convert through the native application, then parse and render every PDF page.
5. Review each rendered page and record warnings or deferred checks explicitly.
6. If a real issue is observed, repair the authoritative source or PPTX, then repeat native acceptance and visual QA.
7. Keep the formal source in the project workspace and copy the accepted artifact to a Windows-local preview/delivery directory; record both SHA-256 values.

The shared implementation and evidence vocabulary are provided by
[academic-workstation](https://github.com/Confidence-huang/academic-workstation), validated here
with version `v0.2.0`. A Linux or CI environment may report native Office as unavailable; it must
not turn that state into a false pass.

## Dependencies and boundaries

- Core generation: a compatible presentation-generation capability.
- Optional structured pages: an independently installed structured-page capability.
- Optional image pages: an independently installed editable image-reconstruction capability.
- Native validation: Microsoft PowerPoint installed on a compatible Windows host; its license is not included.
- Shared QA: [academic-workstation](https://github.com/Confidence-huang/academic-workstation); this repository does not copy its acceptance implementation.
- Fonts and templates: supplied by the user or installed host; this repository does not distribute system or commercial fonts.

The optional specialist capabilities are external dependencies. Their source, license, and version
must be audited in the target environment before use. This repository does not vendor their
implementation, assets, or private runtime files.

## Quick start

From the repository root, the deterministic route smoke is dependency-free:

```bash
uv sync
uv run python scripts/route_ppt_workflow.py \
  --entry-file examples/synthetic/entry.txt \
  --input-manifest examples/synthetic/input-manifest.json \
  --output-root outputs \
  --windows-copy delivery \
  --output outputs/route.json
uv run python -m unittest discover -s tests -p 'test_*.py'
```

The command does not start PowerPoint. Native acceptance requires the compatible Windows/Office
environment and the shared Academic Workstation QA interface.

## Repair loop

```text
Generate → native QA → PDF/visual QA → repair source or PPTX
         → native reopen → PDF/visual QA → final evidence
```

Editing only a final PDF is not an accepted repair. If no issue is observed, record
`NOT_NEEDED` with the checks that justified that result.

## Known limitations

- Some Office builds have a COM parameter-binding compatibility issue with
  `Presentation.ExportAsFixedFormat`; a native `SaveAs(PDF)` fallback is valid only when recorded
  as `PASS_WITH_WARNING` and followed by the complete PDF/visual QA chain.
- Optional specialist capabilities may not be installed on every host.
- Results depend on installed Office versions, fonts, templates, and source materials.
- Reconstructing a flattened image as editable objects is necessarily approximate.
- Native Office acceptance cannot be represented by a Linux CI green check.

## Public example

`examples/synthetic/` is intentionally small and contains only self-authored synthetic input.
Every public fixture is marked:

```text
SYNTHETIC TEST DATA
NOT RESEARCH RESULTS
```

No private deck, rendered acceptance bundle, user image, system font, or native Office lock file
belongs in this repository.

## Related repositories

- QA and acceptance infrastructure: [academic-workstation](https://github.com/Confidence-huang/academic-workstation)
- Academic paper workflow: [academic-paper-workflow](https://github.com/Confidence-huang/academic-paper-workflow)
- The broader `academic-research-router` remains a local orchestration layer and is intentionally not published here.

## Upstream and local installation

This GitHub repository is the upstream distribution for the workflow contract. The local active
Skill remains one configured installation entity; cloning this repository must not create a second
active copy. Before promoting an update, inspect the diff, create a recovery point, run the route
and contract checks, and then reload the local Skill registry. Do not automatically overwrite a
working installation from GitHub.

## License

The workflow contract and scripts in this repository are released under the MIT License. External
capabilities, Microsoft software, fonts, templates, and third-party assets retain their own terms.
