"""Check an independent design inventory against a manual review. No image scoring."""
import argparse
import html
import json
import math
import os
import struct
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import quote

LABEL = dict(match="Matched", code="Screenshot needed", diff="Mismatch",
             decision="Decision needed", exception="Exception", open="Unverified")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate key {key}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def esc(value):
    return html.escape(str(value), quote=True)


def link(path, out):
    return esc(quote(os.path.relpath(path, out.parent), safe="/."))


def existing(base, value):
    if not value:
        return None
    require(isinstance(value, str) and not Path(value).is_absolute(),
            f"Expected a relative path, got {value!r}")
    path = (base / value).resolve()
    return path if path.is_file() and path.stat().st_size else None


def png(path):
    if not path:
        return None
    with path.open("rb") as stream:
        data = stream.read(24)
        if len(data) != 24 or data[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
            return None
        stream.seek(-12, 2)
        if stream.read(12) != b"\x00\x00\x00\x00IEND\xaeB\x60\x82":
            return None
    size = struct.unpack(">II", data[16:])
    return size if min(size) else None


def viewport(entry):
    value = entry["viewport"]
    require(isinstance(value, list) and len(value) == 2 and
            all(type(n) is int and n > 0 for n in value),
            f"Expected viewport width and height in CSS px, got {value!r}")
    return tuple(value)


def fits(size, view, entry):
    scale = entry.get("scale", 1)
    require(type(scale) in (int, float) and math.isfinite(scale) and scale > 0,
            f"Invalid PNG scale {scale!r}")
    return size and all(abs(n - css * scale) < 1 for n, css in zip(size, view))


def frame(title, path, size, out, overlay=None):
    if not size:
        return f"<figure><figcaption>{title}</figcaption>Missing PNG</figure>"
    url = link(path, out)
    layer = (f'<img class="overlay" loading="lazy" src="{link(overlay, out)}" alt="">' if overlay else "")
    return (f'<figure><figcaption>{title} · {size[0]} × {size[1]}</figcaption>'
            f'<a href="{url}"><img loading="lazy" src="{url}" alt="{title}">{layer}</a></figure>')


def render(args):
    scope, review = read(args.scope), read(args.review)
    require(isinstance(scope, list) and scope and isinstance(review, dict),
            "Expected a nonempty array of targets and an object of review results")
    require(args.build.strip(), "Missing build ID")
    ids, originals, seen_frames = set(), set(), Counter()
    for state in scope:
        key = state["id"]
        require(isinstance(key, str) and key.strip() and key not in ids, f"Invalid or duplicate ID {key}")
        ids.add(key)
        originals.update(existing(args.scope.parent, state.get(k)) for k in ("before", "target"))
        require(isinstance(state["checks"], dict) and state["checks"], f"{key} has no checks")
        actual = existing(args.review.parent, review.get(key, {}).get("actual"))
        if actual:
            seen_frames[actual] += 1
    require(not (review.keys() - ids), f"Unknown IDs {sorted(review.keys() - ids)}")
    cards, states, decisions = [], Counter(), Counter()
    counts = {}
    for state in scope:
        key = state["id"]
        result = review.get(key, {})
        answers = result.get("checks", {})
        require(isinstance(answers, dict) and not (answers.keys() - state["checks"].keys()),
                f"{key} contains unknown checks")
        before, target = [existing(args.scope.parent, state.get(k)) for k in ("before", "target")]
        actual = existing(args.review.parent, result.get("actual"))
        bs, ts, ac = map(png, (before, target, actual))
        view = viewport(state)
        label = f"{view[0]} × {view[1]}"
        observed = viewport(result) if "viewport" in result else None
        issues = []
        if result and observed != view:
            issues.append("Viewport differs or is missing")
        if result and not result.get("browser", "").strip():
            issues.append("Missing browser")
        if result and state.get("browser") and state["browser"] != result.get("browser"):
            issues.append("Browser differs from the target")
        if ts and not fits(ts, view, state):
            issues.append("Target dimensions do not match the viewport and scale")
        if ac and observed and not fits(ac, observed, result):
            issues.append("Screenshot dimensions do not match the viewport and scale")
        if not ts:
            issues.append("Missing target PNG")
        if not ac:
            issues.append("Missing page screenshot")
        if result and result.get("build") != args.build:
            issues.append("Version differs or is missing")
        if actual and (actual in originals or seen_frames[actual] > 1):
            issues.append("Reused screenshot file")
        comparable = ts and ac and observed == view and fits(ts, view, state) and fits(ac, view, result)
        if ts and ac and not comparable:
            issues.append("Overlay unavailable")
        rows, flags = [], set()
        for cid, spec in state["checks"].items():
            title = spec if isinstance(spec, str) else spec["text"]
            require(isinstance(title, str) and title.strip(), f"{key}/{cid} has no description")
            item = answers.get(cid, {})
            status = item.get("status", "open")
            require(status in LABEL, f"{key}/{cid} has unknown status {status}")
            proof = existing(args.review.parent, item.get("proof"))
            note = item.get("note", "").strip()
            missing = []
            if status in ("match", "exception"):
                if not note:
                    missing.append("missing observation")
                if (isinstance(spec, dict) and spec.get("evidence") or item.get("proof")) and not proof:
                    missing.append("missing evidence")
                if issues or missing:
                    status = "open"
            proof_link = f'<a href="{link(proof,args.out)}">Evidence</a>' if proof else ""
            flags.add(status)
            decisions[status] += 1
            rows.append(f'<li><b>{LABEL[status]}</b> · {esc(cid)} · {esc(title)}'
                        f'<div>{esc(note)} {", ".join(missing)} {proof_link}</div></li>')
        category = "match" if flags == {"match"} else (
            "exception" if flags <= {"match", "exception"} else "open")
        states[category] += 1
        counts.setdefault(label, Counter())[category] += 1
        images = (frame("Before", before, bs, args.out) + frame("Target", target, ts, args.out, actual if comparable else None)
                  + frame("Site", actual, ac, args.out))
        control = ""
        if comparable:
            control = ('<label>Overlay site screenshot on target '
                       '<input type="range" min="0" max="100" value="0" '
                       'oninput="this.closest(\'article\').style.setProperty(\'--alpha\',this.value/100)"></label>')
        browser = result.get("browser") or state.get("browser") or "—"
        cards.append(f'<article class="{category}" data-view="{label}" style="--width:{view[0]}px"><h2>{esc(key)} · {esc(state["name"])}</h2>'
                     f'<p>{label} CSS px · {esc(browser)} · version {esc(result.get("build", "—"))}</p>'
                     f'<p class="warning">{" · ".join(issues)}</p>'
                     f'{control}<section>{images}</section><ul>{"".join(rows)}</ul></article>')
    summary = (f'Variants matched {states["match"]}/{len(scope)}, '
               f'exceptions {states["exception"]}, open {states["open"]}. '
               f'Checks matched {decisions["match"]}/{sum(decisions.values())}.')
    options = "".join(f'<option value="{label}">{label} · {cnt["match"]}/{sum(cnt.values())}</option>'
                      for label, cnt in counts.items())
    page = PAGE.replace("@options@", options).replace("@summary@", esc(summary)).replace("@build@", esc(args.build))
    require(args.out.suffix.lower() == ".html" and not args.out.is_symlink(), "Choose an .html file that is not a symbolic link")
    if args.out.exists():
        with args.out.open("rb") as current:
            require(current.read(64).startswith(b"<!doctype html><!-- web-design-review -->"),
                    "Choose another file name. This file was created outside review.py")
    args.out.write_text(page + "".join(cards) + "</main></html>", encoding="utf-8")
    print(summary)
    return int(states["match"] != len(scope))


PAGE = """<!doctype html><!-- web-design-review -->
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Visual review</title>
<style>
*{box-sizing:border-box}body{font:16px/1.5 system-ui;color:#172431;background:#f2f4f5;margin:0}
header,main{max-width:1660px;margin:auto;padding:20px 3vw}main{padding-top:0}
h1,h2{font-size:clamp(20px,2vw,28px);line-height:1.2;overflow-wrap:anywhere}
h2{font-size:20px}article{background:white;border-radius:15px;padding:12px 2vw;margin-bottom:24px}
section{display:grid;grid-template-columns:repeat(3,minmax(260px,1fr));gap:1vw;overflow:auto;align-items:start}
figure{margin:0;position:relative}img{width:100%;display:block}figcaption{padding:10px 0;font-size:14px;white-space:nowrap}
figure a{position:relative;display:block;outline-offset:-3px}figure a:focus-visible{outline:3px solid #2045de}
li{margin:.65em 0}li div{color:#48546c}input{vertical-align:middle;accent-color:#175995}
select{font:inherit;padding:.3em;border-radius:6px}label{display:inline-block;margin:4px 1.2em 4px 0}
.warning,article:not(.match) h2{color:#93421b}.warning:empty{display:none}
.overlay{position:absolute;inset:0;opacity:var(--alpha,0);pointer-events:none}
body:has(#hide:checked) .match{display:none}
body:has(#focus:checked) section{display:block}
body:has(#focus:checked) figure:not(:nth-child(2)){display:none}
body:has(#focus:checked) figure{width:min(100%,var(--width));margin:auto}
</style>
<header><h1>Visual review · @build@</h1><p>@summary@</p>
<p>Results reflect the reviewer's findings. Select an image to view it at full size.</p>
<label>Viewport in CSS px <select onchange="for(const a of document.querySelectorAll('article')) a.hidden=!!this.value &amp;&amp; a.dataset.view!==this.value"><option value="">All sizes</option>@options@</select></label>
<label><input id="hide" type="checkbox"> Hide matching variants</label>
<label><input id="focus" type="checkbox"> Enlarge target for overlay</label></header>
<main>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("--build", required=True)
    parser.add_argument("--out", type=Path, required=True)
    try:
        return render(parser.parse_args())
    except (ValueError, KeyError, AttributeError, OverflowError, TypeError, OSError) as err:
        print(f"Invalid data — {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
