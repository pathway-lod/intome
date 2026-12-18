#!/usr/bin/env python3
"""One placement page per term: where it sits in the hierarchy, up to BFO.

    make_term_diagrams.py <intome.nt> <outdir> [--terms-csv <ontology_terms.csv>]

Writes <outdir>/<PREFIX>_<LOCAL>.md for every term IntOmE defines or deliberately
imports, plus a README.md index and a self-contained index.html that shows every
diagram on one page.

This replaces make_term_diagrams.py of the MIPRIMO repository (branch
review-evidence-model, commit 0f48473), which generated
specification/term_placement/ in lod-pathways-community by hand on a side branch.
Two things change by moving it here:

  * The parents come from the ontology rather than from a spreadsheet column, so
    a diagram cannot disagree with the axioms it is drawing. The old pages were
    generated before the ontology existed as a build artefact.
  * It runs in the Pages workflow on every commit, so the pages cannot go stale
    the way the MIPRIMO-era ones did.

Input is the MERGED N-Triples closure -- the release, not the edit file. The
edit file asserts a term's direct parents but not its ancestors, and the
diagrams go all the way up. N-Triples is used for the same reason as in
make_term_pages.py: full IRIs on every line, so no prefix resolution and no
parser dependency in the publishing step.

Which terms get a page:

  * every term in the IntOmE namespace, and
  * every term seeded in src/ontology/imports/*_terms.txt -- the public terms
    IntOmE reuses on purpose, as opposed to the hundreds that arrive in the
    import modules only as ancestors of those.

Imported terms keep only their parents here, not their other axioms; that is
what the import modules carry and what a placement diagram needs.

--terms-csv is optional. With it, each page also states which `lodp:` placeholder
term it replaces and which spreadsheet rows asked for it, read from
specification/ontology_terms.csv of lod-pathways-community. Without it those
lines are omitted rather than guessed.
"""
import csv
import html
import re
import sys
from collections import defaultdict
from pathlib import Path

NS = "https://w3id.org/intome/"
OBO = "http://purl.obolibrary.org/obo/"
OWL = "http://www.w3.org/2002/07/owl#"
RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
LABEL = "http://www.w3.org/2000/01/rdf-schema#label"
COMMENT = "http://www.w3.org/2000/01/rdf-schema#comment"
DEFINITION = OBO + "IAO_0000115"
SUBCLASS = "http://www.w3.org/2000/01/rdf-schema#subClassOf"
SUBPROP = "http://www.w3.org/2000/01/rdf-schema#subPropertyOf"

TRIPLE = re.compile(r'^<([^>]+)>\s+<([^>]+)>\s+(<[^>]+>|"(?:[^"\\]|\\.)*")')
TERM_ID = re.compile(r"^INTOME_[0-9]{7}$")

# The relations IntOmE declares are object properties; everything else it
# declares is a class. Annotation properties are not placed.
CLASS_TYPES = {OWL + "Class"}
PROP_TYPES = {OWL + "ObjectProperty"}


def curie(iri: str) -> str:
    """OBO and IntOmE IRIs as PREFIX:LOCAL; anything else unchanged."""
    if iri.startswith(OBO):
        local = iri[len(OBO):]
        if "_" in local:
            prefix, _, rest = local.partition("_")
            return f"{prefix}:{rest}"
        return local
    if iri.startswith(NS):
        local = iri[len(NS):]
        if TERM_ID.match(local):
            return "INTOME:" + local[len("INTOME_"):]
        return local
    return iri


def unescape(literal: str) -> str:
    """The body of an N-Triples quoted literal, with its escapes undone."""
    body = literal[1:literal.rindex('"')]
    return (body.replace(r"\\n", "\n").replace(r"\"", '"')
                .replace(r"\t", "\t").replace(r"\\", "\\"))


class Graph:
    def __init__(self, nt: Path):
        self.labels: dict[str, set[str]] = defaultdict(set)
        self.definitions: dict[str, set[str]] = defaultdict(set)
        self.comments: dict[str, set[str]] = defaultdict(set)
        self.parents: dict[str, list[str]] = defaultdict(list)
        self.types: dict[str, set[str]] = defaultdict(set)

        for line in nt.read_text(encoding="utf-8").splitlines():
            m = TRIPLE.match(line.strip())
            if not m:
                continue
            subj, pred, obj = m.groups()
            if subj.startswith("_:"):          # blank node: a restriction, not a term
                continue
            if obj.startswith('"'):
                text = unescape(obj)
                if pred == LABEL:
                    self.labels[subj].add(text)
                elif pred == DEFINITION:
                    self.definitions[subj].add(text)
                elif pred == COMMENT:
                    self.comments[subj].add(text)
            else:
                target = obj[1:-1]
                if pred == RDF_TYPE:
                    self.types[subj].add(target)
                elif pred in (SUBCLASS, SUBPROP) and not target.startswith("_:"):
                    # A named parent only. An anonymous superclass is an OWL
                    # restriction; it has no place in a placement diagram.
                    if target not in self.parents[subj]:
                        self.parents[subj].append(target)

    def name(self, iri: str) -> str:
        """The term's label, chosen deterministically.

        A merged closure can carry more than one rdfs:label for one term, when
        several import modules mirror it from different releases of its home
        ontology -- IAO:0000027 is "data entity" in iao_import and "data item" in
        the COB, ECO, OBI and STATO modules. The N-Triples gives no clue which
        module a triple came from, so the label cannot be picked by provenance
        here; taking the alphabetically first keeps the output identical from one
        build to the next, and conflicts() reports every such term so the real
        fix happens in the ontology rather than being hidden by this script.
        """
        return self.pick(self.labels, iri) or curie(iri)

    @staticmethod
    def pick(store: dict[str, set[str]], iri: str) -> str:
        got = store.get(iri)
        return sorted(got)[0] if got else ""

    def parents_of(self, iri: str) -> list[str]:
        """The asserted named parents, in label order.

        Sorted rather than left in triple order: the order a parent appears in
        depends on how the closure happened to be serialised, and leaving it
        alone made the same hierarchy produce different files from the plain
        merge and from the annotated release.
        """
        return sorted(self.parents.get(iri, ()),
                      key=lambda i: (self.name(i).lower(), i))

    def text(self, iri: str) -> str:
        """The definition, or the comment when there is no definition."""
        return self.pick(self.definitions, iri) or self.pick(self.comments, iri)

    def conflicts(self, among: set[str]) -> list[tuple[str, str, list[str]]]:
        """Terms carrying more than one label, definition or comment."""
        out = []
        for what, store in (("label", self.labels),
                            ("definition", self.definitions),
                            ("comment", self.comments)):
            for iri in among:
                if len(store.get(iri, ())) > 1:
                    out.append((curie(iri), what, sorted(store[iri])))
        return sorted(out)

    def kind(self, iri: str) -> str:
        if self.types[iri] & PROP_TYPES:
            return "relation"
        if self.types[iri] & CLASS_TYPES:
            return "class"
        return "term"

    def ancestors(self, iri: str) -> set[str]:
        """Every named ancestor, following subClassOf and subPropertyOf."""
        seen, stack = set(), list(self.parents.get(iri, ()))
        while stack:
            node = stack.pop()
            if node in seen:
                continue
            seen.add(node)
            stack.extend(self.parents.get(node, ()))
        return seen


def mermaid(g: Graph, focus: str) -> str:
    """A bottom-up diagram of the focus term and all of its ancestors.

    Arrows point from a term to its parent. Nodes are numbered with the focus
    first and the rest in label order, so regenerating an unchanged hierarchy
    produces an identical file and the diff stays readable.
    """
    nodes = [focus] + sorted(g.ancestors(focus), key=lambda i: (g.name(i).lower(), i))
    index = {iri: f"n{i}" for i, iri in enumerate(nodes)}
    lines = ["```mermaid", "graph BT"]
    for iri in nodes:
        # <br/> is markup inside the Mermaid label, so the text around it is
        # escaped but the tag itself is not.
        lines.append(f'  {index[iri]}["{g.name(iri)}<br/>{curie(iri)}"]')
    for iri in nodes:
        for parent in g.parents_of(iri):
            if parent in index:
                lines.append(f"  {index[iri]} --> {index[parent]}")
    lines += [f"  class {index[focus]} focus",
              "  classDef focus stroke-width:3px", "```"]
    return "\n".join(lines)


def source_of(iri: str) -> str:
    if iri.startswith(NS):
        return "IntOmE (new term)"
    return curie(iri).split(":")[0]


def page(g: Graph, iri: str, replaces: str, rows: list[str]) -> str:
    name, cid = g.name(iri), curie(iri)
    out = [f"# {name} ({cid})", "",
           "[All terms](README.md)", "",
           f"- **Kind:** {g.kind(iri)}",
           f"- **Source:** {source_of(iri)}",
           f"- **IRI:** `{iri}`"]
    if replaces:
        out.append(f"- **Replaces:** `{replaces}`")
    parents = ", ".join(curie(p) for p in g.parents_of(iri))
    out.append(f"- **Parent(s):** {parents or 'none asserted'}")
    text = g.text(iri)
    if text:
        out += ["", "> " + text.replace("\n", "\n> ")]
    out += ["", mermaid(g, iri), ""]
    if rows:
        out.append(f"Spreadsheet row(s): {', '.join(rows)}.")
    elif iri.startswith(NS):
        out.append("No spreadsheet row of its own "
                   "(added to IntOmE from the pilots' vocabulary).")
    return "\n".join(out) + "\n"


HTML_HEAD = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Term placement &mdash; IntOmE</title>
<style>
 body{font:16px/1.5 system-ui,sans-serif;margin:0 auto;padding:1.5rem;max-width:60rem}
 h1{margin-bottom:.25rem} .sub{color:#555;margin-top:0}
 .controls{position:sticky;top:0;background:#fff;padding:.75rem 0;border-bottom:1px solid #ddd}
 input,select{font:inherit;padding:.3rem}
 section{border-top:1px solid #eee;padding-top:1rem;margin-top:1rem}
 section[hidden]{display:none} code{background:#f4f4f4;padding:0 .2rem}
 dl{display:grid;grid-template-columns:max-content 1fr;gap:.2rem .75rem;margin:.5rem 0}
 dt{font-weight:600} dd{margin:0} blockquote{border-left:3px solid #ccc;margin:.5rem 0;padding-left:.75rem;color:#333}
</style></head><body>
<h1>Term placement in IntOmE</h1>
<p class="sub">One entry per term: where it sits in the hierarchy, as a diagram of
the term and all of its ancestors. Arrows point from a term to its parent
(<em>is a</em> for classes, <em>sub-property of</em> for relations). Generated
from the merged ontology by <code>scripts/make_term_diagrams.py</code>; do not
edit by hand.</p>
<div class="controls">
 <select id="jump" aria-label="Jump to a term"><option value="">Jump to a term&hellip;</option></select>
 <input id="q" type="search" placeholder="Search a term" size="24" aria-label="Search a term">
 <select id="src" aria-label="Filter by source"><option value="">All sources</option></select>
 <span id="count"></span>
</div>
"""

HTML_TAIL = """<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
mermaid.initialize({startOnLoad:true,theme:"neutral"});
const secs=[...document.querySelectorAll("section")],q=document.getElementById("q"),
 src=document.getElementById("src"),count=document.getElementById("count"),
 jump=document.getElementById("jump");
for(const s of [...new Set(secs.map(s=>s.dataset.source))].sort())
 src.add(new Option(s,s));
// One entry per term, IntOmE's own first, so a reviewer can go straight to the
// term they are checking instead of scrolling 67 diagrams.
for(const s of secs)
 jump.add(new Option(`${s.dataset.label} (${s.dataset.curie})`,s.id,false,false));
function filter(){
 const t=q.value.toLowerCase();let n=0;
 for(const s of secs){
  const ok=(!t||s.dataset.name.includes(t))&&(!src.value||s.dataset.source===src.value);
  s.hidden=!ok;n+=ok;}
 count.textContent=` ${n} of ${secs.length} terms`;}
q.oninput=src.onchange=filter;
jump.onchange=()=>{
 if(!jump.value)return;
 // Clear the filters first: a hidden section cannot be scrolled to.
 q.value="";src.value="";filter();
 const el=document.getElementById(jump.value);
 el.scrollIntoView({behavior:"smooth",block:"start"});
 location.hash=jump.value;};
filter();
</script></body></html>
"""


def one_html_section(g: Graph, iri: str, replaces: str, rows: list[str]) -> str:
    name, cid = g.name(iri), curie(iri)
    e = html.escape
    rowspec = ", ".join(rows) if rows else "\u2014"
    dl = [("Kind", e(g.kind(iri))), ("Source", e(source_of(iri))),
          ("IRI", f"<code>{e(iri)}</code>")]
    if replaces:
        dl.append(("Replaces", f"<code>{e(replaces)}</code>"))
    dl.append(("Parent(s)",
               e(", ".join(curie(p) for p in g.parents_of(iri)) or "none asserted")))
    dl.append(("Spreadsheet row(s)", e(rowspec)))
    text = g.text(iri)
    body = f"<blockquote>{e(text)}</blockquote>" if text else ""
    # The Mermaid source goes in verbatim; it is generated, not user input.
    diagram = mermaid(g, iri).removeprefix("```mermaid\n").removesuffix("\n```")
    anchor = cid.replace(":", "_")
    return (f'<section id="{e(anchor)}" data-name="{e(name.lower())} {e(cid.lower())}" '
            f'data-label="{e(name)}" data-curie="{e(cid)}" '
            f'data-source="{e(source_of(iri))}">\n'
            f'<h2>{e(name)} '
            f'<small>({e(cid)})</small></h2>\n'
            + "<dl>" + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in dl) + "</dl>\n"
            + body + f'\n<pre class="mermaid">\n{diagram}\n</pre>\n</section>\n')


def read_csv_columns(path: Path) -> tuple[dict[str, str], dict[str, list[str]]]:
    """Map term IRI -> the lodp: term it replaces, and -> spreadsheet row ids.

    The spreadsheet is the requirements table of lod-pathways-community. Only
    two of its columns are used here, and a column that is missing is treated
    as absent rather than fatal: this script's own output must not depend on a
    file in another repository being shaped a particular way.
    """
    replaces: dict[str, str] = {}
    rows: dict[str, list[str]] = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            iri = (row.get("iri") or "").strip()
            if not iri:
                continue
            rid = (row.get("id") or row.get("row") or "").strip()
            if rid:
                rows[iri].append(rid)
            old = (row.get("replaces") or row.get("placeholder") or "").strip()
            if old:
                replaces.setdefault(iri, old)
    return replaces, dict(rows)


def main(argv: list[str]) -> int:
    if len(argv) not in (2, 4) or (len(argv) == 4 and argv[2] != "--terms-csv"):
        print(__doc__)
        return 2
    nt, out = Path(argv[0]), Path(argv[1])
    replaces, rows = ({}, {})
    if len(argv) == 4:
        replaces, rows = read_csv_columns(Path(argv[3]))

    g = Graph(nt)

    # The IntOmE terms, plus the public terms the imports deliberately seed.
    placed = {i for i in g.labels if i.startswith(NS) and TERM_ID.match(i[len(NS):])}
    seeds = sorted(Path("src/ontology/imports").glob("*_terms.txt"))
    for seed in seeds:
        for line in seed.read_text(encoding="utf-8").splitlines():
            iri = line.strip()
            if iri and not iri.startswith("#"):
                placed.add(iri)

    missing = sorted(i for i in placed if i not in g.labels)
    if missing:
        # A seeded term with no label in the closure means its import module did
        # not actually bring it in -- the failure that put `part of` in the BFO
        # seed list and left BFO empty. It must not pass silently.
        print("seeded terms absent from the merged ontology:", file=sys.stderr)
        for iri in missing:
            print(f"  {curie(iri)}  {iri}", file=sys.stderr)
        return 1
    if not placed:
        print(f"no IntOmE terms found in {nt}", file=sys.stderr)
        return 1

    for cid, what, values in g.conflicts(placed):
        # A warning, not an error: the pages are still correct and identical
        # build to build. The ontology is what needs fixing.
        print(f"warning: {cid} has {len(values)} {what}s; using {values[0]!r}",
              file=sys.stderr)
        for v in values[1:]:
            print(f"         not {v!r}", file=sys.stderr)

    out.mkdir(parents=True, exist_ok=True)
    ordered = sorted(placed, key=lambda i: (source_of(i) != "IntOmE (new term)",
                                            g.name(i).lower()))

    index = ["# Term placement in IntOmE", "",
             "One page per term: where the term sits in the IntOmE ontology, as a",
             "diagram of the term and all its ancestors. Arrows point from a term to",
             "its parent (*is a* for classes, *sub-property of* for relations).", "",
             "All diagrams on one page, with a dropdown of every term, a search",
             "box and a filter by source ontology:",
             "<https://pathway-lod.github.io/intome/term_placement/>", "",
             "Generated from the merged ontology by `scripts/make_term_diagrams.py`;",
             "do not edit by hand. Imported terms keep only their parents, not their",
             "other axioms.", "",
             "| Term | ID | Kind | Source | Parent(s) |", "|---|---|---|---|---|"]
    sections = []
    for iri in ordered:
        name = g.name(iri)
        fname = curie(iri).replace(":", "_") + ".md"
        (out / fname).write_text(
            page(g, iri, replaces.get(iri, ""), rows.get(iri, [])), encoding="utf-8")
        parents = ", ".join(curie(p) for p in g.parents_of(iri)) or "\u2014"
        index.append(f"| [{name}]({fname}) | {curie(iri)} | {g.kind(iri)} "
                     f"| {source_of(iri)} | {parents} |")
        sections.append(one_html_section(g, iri, replaces.get(iri, ""),
                                         rows.get(iri, [])))

    (out / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    (out / "index.html").write_text(HTML_HEAD + "".join(sections) + HTML_TAIL,
                                    encoding="utf-8")
    print(f"wrote {len(ordered)} placement pages to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
