# Product Growth AI Content Automation

This project automates content generation for Product Growth AI across five tracks:

- Daily insights
- Learn content
- Tools library
- Services catalog
- Meeting prep

The generator reads structured source files, applies templates, and renders
Markdown outputs in parallel to keep content production consistent and fast.

## Quick start

```bash
python3 scripts/generate_content.py
```

Outputs are written to `content_outputs/` as Markdown files.

## Project layout

- `content_sources/`: Structured source data (JSON)
- `templates/`: Markdown templates per content track
- `content_outputs/`: Generated Markdown outputs
- `scripts/`: Automation scripts

## How it works

The generator loads each source file, maps it to a template, and renders the
final content. All five tracks are processed concurrently using a thread pool
so that a single command can update everything at once.
