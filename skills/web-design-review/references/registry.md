# Responsive design evidence register

Use equivalent team tooling if available. Otherwise use [review.py](../scripts/review.py) with Python 3.9+ and the standard library. It generates a local HTML gallery with a viewport filter, before/target/site comparisons, enlarged targets, and a screenshot overlay. It checks whether the manual review has supporting evidence. The reviewer judges visual quality and verifies the observations.

## Target inventory

Before implementation, build scope.json from the original list of routes, states, and sizes. Keep stable IDs and a versioned set of targets. Give each reference size its own entry. If the task requires multiple engines, input modes, or themes, include them in IDs and names. For a required browser, put the same browser name in both files. Keep other conditions and reproduction steps in a linked review log.

```json
[
  {
    "id":"catalog.filtered.mobile",
    "name":"Catalog · filtered · touch",
    "viewport":[390,844],
    "scale":1,
    "before":"before/mobile.png",
    "target":"targets/mobile.png",
    "checks":{
      "count":"The item count appears next to the heading",
      "back":{"text":"Going back preserves filters and scroll position","evidence":true}
    }
  },
  {
    "id":"catalog.filtered.desktop",
    "name":"Catalog · filtered · keyboard",
    "viewport":[1440,900],
    "target":"targets/desktop.png",
    "checks":{"layout":"Filters and results align along the first row"}
  }
]
```

Use a visible-viewport PNG for the primary image. Enter viewport width and height in whole CSS pixels. The scale field is the actual number of PNG pixels per CSS pixel and defaults to 1. A 780×1688 PNG for a 390×844 viewport has scale 2. If a tool captures logical pixels at DPR 2, use scale 1. Record actual DPR and zoom separately. Attach full-page views, crops, recordings, observations at intermediate widths, and interaction logs as additional evidence.

## Observations

Start review.json with an empty object `{}`. For each ID record actual conditions, a fresh screenshot path, and an individual status and observation per check. This example shows a partial review.

```json
{
  "catalog.filtered.mobile":{
    "build":"preview-42",
    "browser":"Chromium",
    "viewport":[390,844],
    "scale":2,
    "actual":"screens/mobile.png",
    "checks":{
      "count":{"status":"match","note":"The count aligns with the heading baseline"},
      "back":{"status":"diff","note":"The filter persists but the scroll position resets","proof":"recordings/back.webm"}
    }
  }
}
```

Use `match` for a verified match, `code` for a code change awaiting a screenshot, `diff` for a mismatch, `decision` for an unresolved choice, `exception` for a justified departure, and `open` for an unchecked item. A check with `evidence: true` requires a proof file such as a recording or observation log. All paths are relative to their respective JSON files. Use trusted local materials only. Give each variant its own actual screenshot.

## Run the generator

```sh
python3 /path/to/web-design-review/scripts/review.py scope.json review.json --build preview-42 --out review.html
```

Use the installed skill's path and the current preview version, including local edits. Revisit dependent checks when a target changes. The script cannot tell whether a mockup changed on disk. The HTML uses relative links, so preserve the directory structure when moving a review.

Exit code 0 means every check has a matching record, 1 means open items or exceptions, and 2 means invalid data. Code 1 is expected during an initial pass. Inspect the gallery visually and reconcile the target list with the original scope. A missing target or stale build leaves visual acceptance open.
