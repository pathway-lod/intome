#!/usr/bin/env python3
"""One HTML page per term, at <out>/<LocalID>/index.html.

GitHub Pages cannot negotiate on Accept and cannot rewrite paths, so a term IRI
that the w3id rules send to <site>/Claim is only answered if <site>/Claim/
exists. This writes those directories.

Input is the N-Triples serialisation, not the Turtle one: N-Triples always
writes IRIs out in full, so a line can be read without resolving prefixes and
without a parser dependency in the publishing step.

Each page states the term, its parents and the namespace it belongs to -- the
minimum a namespace document must do. The ancestor diagrams the manuscript
describes come from the ODK documentation target, not from here.

    make_term_pages.py <intome.nt> <outdir> <version>
"""
import html
import re
import sys
from collections import defaultdict
from pathlib import Path

NS = "https://w3id.org/intome/"
LABEL = "http://www.w3.org/2000/01/rdf-schema#label"
COMMENT = "http://www.w3.org/2000/01/rdf-schema#comment"
PARENTS = ("http://www.w3.org/2000/01/rdf-schema#subClassOf",
           "http://www.w3.org/2000/01/rdf-schema#subPropertyOf")

TRIPLE = re.compile(r'^<([^>]+)>\s+<([^>]+)>\s+(<[^>]+>|"(?:[^"\\]|\\.)*")')

# Only real term identifiers get a page. The namespace also contains IRIs that
# are not terms -- the ontology IRI https://w3id.org/intome/intome.owl is in
# every merged release, and its local part "intome.owl" collides with the
# published file of that name. Matching the ID convention excludes those.
TERM_ID = re.compile(r"^INTOME_[0-9]{7}$")

def main(nt: Path, out: Path, version: str) -> int:
    terms: dict[str, dict[str, list[str]]] = defaultdict(
        lambda: {"label": [], "comment": [], "parent": []})

    for line in nt.read_text(encoding="utf-8").splitlines():
        m = TRIPLE.match(line.strip())
        if not m:
            continue
        subj, pred, obj = m.groups()
        if not subj.startswith(NS):
            continue
        local = subj[len(NS):]
        if not TERM_ID.match(local):
            continue
        if pred == LABEL and obj.startswith('"'):
            terms[local]["label"].append(obj[1:obj.rindex('"')])
        elif pred == COMMENT and obj.startswith('"'):
            terms[local]["comment"].append(obj[1:obj.rindex('"')])
        elif pred in PARENTS and obj.startswith("<"):
            terms[local]["parent"].append(obj[1:-1])
        else:
            terms[local]  # a term with no label still gets a page

    if not terms:
        print(f"no terms in the {NS} namespace found in {nt}", file=sys.stderr)
        return 1

    for local, e in sorted(terms.items()):
        label = html.escape(e["label"][0] if e["label"] else local)
        comment = html.escape(e["comment"][0]) if e["comment"] else ""
        parents = "".join(
            f'<li><a href="{html.escape(p)}">{html.escape(p)}</a></li>'
            for p in dict.fromkeys(e["parent"]))
        d = out / local
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{label} &mdash; IntOmE</title>
<link rel="alternate" type="text/turtle" href="../intome.ttl">
</head><body>
<p><a href="../">IntOmE</a> &mdash; version {html.escape(version)}</p>
<h1>{label}</h1>
<p><code>{html.escape(NS + local)}</code></p>
{f"<p>{comment}</p>" if comment else ""}
<h2>Asserted parents</h2>
<ul>{parents or "<li>none asserted</li>"}</ul>
<p>This page is the namespace document for one term of IntOmE. The term is
defined by the IntOmE ontology, served in
<a href="../intome.ttl">Turtle</a>, <a href="../intome.jsonld">JSON-LD</a>,
<a href="../intome.rdf">RDF/XML</a> and <a href="../intome.nt">N-Triples</a>.</p>
</body></html>
""", encoding="utf-8")

    print(f"wrote {len(terms)} term pages")
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        raise SystemExit(2)
    raise SystemExit(main(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]))
