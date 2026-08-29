# Operating workflow

The workflow is a source-preserving sequence:

```text
Parse → Route → Build → Structural QA → Native PowerPoint → PDF/render
      → page-by-page visual QA → repair if needed → evidence → delivery
```

The route layer does not generate a deck and the QA layer does not silently rewrite one. This
separation keeps the trigger, command, data, and feedback path visible:

1. The user sentence triggers the route command.
2. The route command reads the input manifest and returns page decisions.
3. A generator reads those decisions and writes the PPTX.
4. Native and visual checks read the PPTX/PDF and write evidence.
5. A real failure sends a repair command back to the authoritative source, then starts the gate chain again.
