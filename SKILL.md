---
name: academic-ppt-workflow
description: Use for ordinary natural-language requests to create, edit, rebuild, preview, or deliver PPTX files; route by input shape, preserve editable structure, require native acceptance and PDF/visual QA, and repair real defects before delivery.
license: MIT
metadata:
  version: "0.1.0"
  scope: "USER"
---

# Academic PPT Workflow

This Skill is the public natural-language entry for PPT requests. The user can say
“帮我做 PPT，按标准流程。” without naming an internal implementation.

## Responsibilities

- Record the exact request and source manifest before generation.
- Keep Presentation-compatible generation as the default deck assembly trunk.
- Attach structured-page or image-reconstruction capabilities only to selected pages whose input shape requires them.
- Require isolated PowerPoint open/save/close/reopen/object readback for every final PPTX.
- Hand PDF structure, page rendering, and visual observations to Academic Workstation.
- Repair the authoritative source or PPTX when QA finds a real issue, then repeat the native and visual gates.
- Keep the WSL/project copy authoritative and hash the Windows-local preview/delivery copy.

The public repository contains the route contract and deterministic adapter. It does not contain
the implementation of Presentation, optional specialist capabilities, PowerPoint, or Academic
Workstation.

## Entry invariant

The request sentence must not need an internal tool name. The route adapter rejects specialist
names in the sentence and derives conditional routes from the input manifest.
