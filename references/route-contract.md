# Route contract

The route adapter emits a JSON decision with `automaticRouting`, the exact entry text, a selected
Presentation main trunk, page-level conditional routes, native/QA gates, and WSL/Windows delivery
fields. The decision is not an acceptance result.

## Required decisions

| Field | Requirement |
| --- | --- |
| `mainTrunk` | Presentation-compatible generation owns narrative and deck assembly. |
| `conditionalRoutes` | Structured or image capability is attached only to matching page kinds. |
| `gates.powerpointNative` | Every final PPTX requires isolated native PowerPoint round-trip. |
| `gates.academicWorkstationQA` | Shared evidence, PDF structure, render, and visual review are required. |
| `repairLoop` | A real defect requires an actual edit followed by native recheck and fresh QA. |
| `previewDelivery` | Formal project output and Windows-local preview/delivery copy are separate and both hashed. |

## Classification

- `ordinary`, `text`: main trunk.
- `data`, `chart`, `table`, `structured`, `complex-structure`, `diagram`, `process`: main trunk plus structured-page route.
- `reference-image`, `raster`, `screenshot`, `flattened`: main trunk plus image-page route.

## Status boundary

Use `PASS`, `PASS_WITH_WARNING`, `FAIL`, `BLOCKED`, `NOT_RUN`, and `NOT_APPLICABLE`. A selected
route with no downstream evidence is not a pass.
