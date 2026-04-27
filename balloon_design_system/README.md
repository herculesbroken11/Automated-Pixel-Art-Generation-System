# Balloon Design System

Phase 2.5 local prototype for generating balloon recipe layouts, previews, JSON exports, and PDF recipe sheets.

This project intentionally uses its own internal Pydantic models and JSON schema. Client reference files are used only to understand construction behavior, count rules, and rendering needs. The client sample JSON structure, field names, and layout organization are not copied.

## Quick Start

```bash
pip install -r requirements.txt
python -m app.main generate --technique duplet_square --subject dinosaur --output outputs/dinosaur_test
```

Expected files:

- `design.json`
- `full_design.png`
- `ribbon.png`
- `color_code.png`
- `recipe.pdf`

## Supported Phase 2 Techniques

- `alternative_size`
- `duplet_square`
- `linking_x`

Each technique currently generates an original deterministic demo pattern. These patterns are internal test/demo layouts, not client sample JSON conversions.

## Technique Capabilities

`alternative_size` models a mixed large/small balloon mural pattern. It records size-role metadata, uses different configured size ids, renders different visual radii, and exports counts by color, size, and color + size.

`duplet_square` models a dense offset duplet grid. Each visible recipe unit defaults to `balloon_quantity = 2`, so visible unit counts remain separate from actual material counts.

`linking_x` models mixed q-link and plain round balloons. Q-link units carry rotation and connection metadata, render as elongated link shapes, and count separately by type, size, color, and color + type + size.

## Example Commands

```bash
python -m app.main generate --technique alternative_size --subject rocket --output outputs/rocket_alt
python -m app.main generate --technique duplet_square --subject dinosaur --output outputs/dinosaur_duplet
python -m app.main generate --technique linking_x --subject christmas_tree --output outputs/tree_linking_x
```

Each output folder contains:

- `design.json`
- `full_design.png`
- `ribbon.png`
- `color_code.png`
- `recipe.pdf`

## Output Files

`design.json` contains the original internal schema, technique metadata, layout units, counts, dimensions, and normalized forward-slash output paths.

`full_design.png` is the full visual mockup with title, technique subtitle, row/column labels, and material legend.

`ribbon.png` is the build-oriented ribbon/column breakdown view with color labels and count legend.

`color_code.png` is the recipe view with color codes rendered inside each unit and a color/material key.

`recipe.pdf` is a printable three-page recipe packet: full design view, recipe layout views, and material summary tables.

## Phase 2.5 Output Quality

Phase 2.5 improves visual presentation without adding API, n8n, or real AI generation:

- larger internal demo patterns for the rocket, dinosaur, and Christmas tree
- clearer PNG headers, legends, row/column labels, outlines, and text contrast
- more polished PDF pages with balanced image placement and material tables
- forward-slash JSON output paths for future API/cloud compatibility

The current patterns are internal examples for validating the recipe engine. They are not final AI-generated customer designs and are not copied from client samples.

## API Wrapper

The FastAPI layer is a thin orchestration wrapper. It validates requests, calls the existing Python generation/export pipeline, and returns normalized artifact paths. Core recipe logic remains in `core/`, `techniques/`, `generation/`, `rendering/`, and `export/`.

Run the API:

```bash
py -m uvicorn api.main:app --reload
```

Open API docs:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
GET http://127.0.0.1:8000/health
```

Windows curl example:

```powershell
curl -X POST "http://127.0.0.1:8000/generate" ^
  -H "Content-Type: application/json" ^
  -d "{\"subject\":\"rocket\",\"technique\":\"alternative_size\",\"variation_count\":1,\"output_format\":\"all\"}"
```

Mac/Linux curl example:

```bash
curl -X POST "http://127.0.0.1:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"subject":"rocket","technique":"alternative_size","variation_count":1,"output_format":"all"}'
```

Sample n8n webhook payload for later orchestration:

```json
{
  "subject": "christmas_tree",
  "technique": "linking_x",
  "target_height_feet": 8,
  "variation_count": 1,
  "output_format": "all",
  "output_dir": "outputs/api_jobs"
}
```

The API currently runs generation synchronously. Background queues, auth, storage uploads, Circle.so posting, n8n workflow files, and real AI image generation are intentionally not implemented yet.

## Tests

```bash
python -m pytest
```

On Windows, use `py -m pytest` if `python` is not on PATH.
