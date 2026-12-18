# IntOmE — Integrative Omics Evidence

An integrative, BFO-rooted ontology for multi-omics evidence in plant specialized
metabolism. Every local and reused term resolves to a single hierarchy rooted in
BFO.

**Namespace IRI: `https://w3id.org/intome/`** — not this repository's URL, and
not the GitHub Pages URL. Those are hosting; the IRI is the identifier, and it is
served through [w3id.org](https://w3id.org/) so that hosting can change without
breaking anything already published.

**Status: pre-release.** The site is published and the files resolve at
`https://pathway-lod.github.io/intome/` as of 18 December 2026, but
`https://w3id.org/intome/` does not redirect to it yet, and the ontology carries
3 of its 16 local terms. See *What is not done* before relying on anything here.

## How the pieces fit

```
https://w3id.org/intome/           the IRI, in papers and in triples
        |  303, negotiated on Accept by the w3id .htaccess
        v
https://pathway-lod.github.io/intome/   this repo's Pages site
        |
        +-- index.html          the namespace document (namespace/index.html)
        +-- intome.ttl|.jsonld|.rdf|.nt   the four serialisations
        +-- intome.owl                    the ontology IRI ODK assigns
        +-- intome/imports/*_import.owl   the import IRIs ODK assigns
        +-- releases/<version>/           the serialisations, per release
        +-- <TermID>/index.html           one page per term
        +-- docs/                         the ODK documentation (mkdocs)
```

The w3id redirect rules live in
`multiomics-prioritization/vocab/w3id/ids/intome/.htaccess`, to be contributed to
[perma-id/w3id.org](https://github.com/perma-id/w3id.org) once the Pages site is
live. **The two must be changed together.** `scripts/build_site.sh` writes every
path the rules expect, and the Pages workflow fails the build if one is missing,
which is the cheapest guard against a namespace that 404s in public.

Content negotiation happens at w3id, not here: GitHub Pages cannot negotiate on
`Accept`, so it only ever serves static files at fixed paths. That is also why
term pages are written as `<TermID>/index.html` rather than relying on server
rewrites.

## Layout

| Path | What it is | Who writes it |
|---|---|---|
| `src/ontology/intome-odk.yaml` | Ontology Development Kit configuration | by hand |
| `src/ontology/intome-edit.owl` | the canonical edit file, where terms are added | by hand, after `odk seed` created it |
| `src/ontology/intome-seed.ttl` | the local term placements, in Turtle for review | by hand |
| `src/ontology/Makefile`, `run.sh`, `imports/`, `src/sparql/` | build, imports and QC targets | `odk seed` |
| `scripts/build_site.sh` | every path the w3id rules redirect to | by hand |
| `scripts/make_term_pages.py` | one HTML page per term | by hand |
| `scripts/make_term_diagrams.py` | one placement page per term, and `/term_placement/` | by hand |
| `term_placement/` | the generated placement pages, committed so GitHub renders them | `make_term_diagrams.py` |
| `namespace/index.html` | the namespace document, published as the site root | by hand |
| `docs/`, `mkdocs.yaml` | the ODK documentation, published under `/docs/` | `odk seed` |
| `.github/workflows/pages.yml` | build the site and the docs, deploy to Pages | by hand |
| `.github/workflows/qc.yml` | ODK's own CI | `odk seed` |

The namespace document is in `namespace/`, not `docs/`, because mkdocs builds
`docs/` and would overwrite `index.html` with its own.

`term_placement/` is at the root and not under `docs/` for the mirror-image
reason: mkdocs would build those pages too, and every one of them links to
`README.md`, which mkdocs does not treat as a page, so it warned on all 25.
The published view of them is the generated `/term_placement/index.html`, which
draws the diagrams itself.

## Browsing the terms

<https://pathway-lod.github.io/intome/term_placement/> shows every term IntOmE
defines or reuses -- 67 of them -- each with its kind, source, IRI, definition and
a diagram of where it sits in the hierarchy, all the way up to BFO. It is linked
from the namespace document at the site root. The page has three ways in:

- a **dropdown listing every term**, which jumps straight to it (and clears the
  filters first, so the term is never hidden when you arrive);
- a **search box** matching label or identifier;
- a **filter by source ontology**, for checking one vocabulary's terms together.

The same pages are committed as markdown in [`term_placement/`](term_placement/)
so GitHub renders them, diagrams included, without the site being up.

**Why this exists, and why it is generated.** A reviewer's first question about a
new vocabulary is where its terms hang off the public ones, and that cannot be
answered from a term list. The earlier version of these pages lived on an
unmerged branch of `lod-pathways-community`, was generated from a spreadsheet
column rather than from the ontology, and still said MIPRIMO months after the
name changed. Here the parents come from the merged closure, so a diagram cannot
disagree with the axioms, and the `pages` workflow regenerates the pages on every
commit and **fails if the committed copy differs**, so they cannot go stale
again. Regenerate them with:

```sh
scripts/make_term_diagrams.py <merged.nt> term_placement
```

The generator reports, rather than hides, what it finds wrong -- see item 4 of
*What is not done*.

## Identifiers

Terms are OBO-style numeric: `https://w3id.org/intome/INTOME_NNNNNNN`, 7 digits,
with the human-readable name carried as `rdfs:label`. **The numbers are the ones
the term-placement table assigns** (`MIPRIMO_NNNNNNN` there, under the project's
former working name), so `INTOME_0000007` is *run* and `INTOME_0000014` is *part
of dataset*. Do not renumber: the table is the source and the pages at
`lod-pathways-community/specification/term_placement/` are generated from it. The range allocated to the
ontology creator in `src/ontology/intome-idranges.owl` is 0--999999. This matches
the ontologies IntOmE imports from and keeps ROBOT's OBO checks and SSSOM
mappings usable. The earlier `intome-seed.ttl` used readable names such as
`intome:Claim`; that convention was **not** adopted, and the file is kept only as
a record of the placements.

A term that IntOmE depends on is listed in the `imports/<id>_terms.txt` of the
ontology that **actually declares** it, which is not always the one its prefix
names. `BFO:0000050` (*part of*) is the example: it is absent from the BFO
release and maintained in RO, so it is requested in `ro_terms.txt`, and
`bfo_terms.txt` is empty until a real BFO class is used. Without the explicit
request a term can still appear, pulled in as a side effect of another
ontology's extraction -- which works until that extraction changes.

## Rebuilding the ODK project

The project was seeded on 18 December 2026 and the generated build system is
committed. To regenerate it after changing `intome-odk.yaml`:

```sh
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD":/work -w /work \
  obolibrary/odkfull /tools/odk.py seed \
  --config src/ontology/intome-odk.yaml --skipgit --clean
```

That writes into `target/intome/`; merge it in by hand rather than over the top,
because four files are ours and not ODK's: `README.md`, the project rules
appended to `.gitignore`, `.github/workflows/pages.yml`, and everything under
`scripts/` and `namespace/`.

**`odk seed` and `odk update` recreate two things that have to be undone.**
First, `mkdocs.yaml` is regenerated with the title unquoted --- and the title
contains a colon, so `site_name: IntOmE: Integrative Omics Evidence` is invalid
YAML and fails the build. Requote it. Second, `.github/workflows/docs.yml` comes
back and must be deleted again: It pushes mkdocs to a `gh-pages` branch, and GitHub
Pages takes its content either from a branch or from Actions, never both. The
namespace site has to be the one that wins, because the w3id IRI resolves into
it, so `pages.yml` builds the mkdocs documentation itself and publishes it under
`/docs/`.

The import modules arrive as stubs. Fetch the real ones before a release:

```sh
cd src/ontology && sh run.sh make all_imports
```

## Releasing

1. Tag and publish a GitHub release, `v<major>.<minor>.<patch>`.
2. The `pages` workflow builds the site, writes `releases/<version>/`, and checks
   every path the w3id rules expect before deploying.
3. Archive the release to Zenodo for a citable DOI.

## What is not done

1. **Only the 16 placed terms are minted.** The specification records a further
   33 local properties and value sets (49 in total) that have no term yet, so a
   record needing them -- anchoring, tool scores, differential results -- cannot
   be written in full. See `contexts/README.md`. They **must not be invented**.
2. ~~Pages is not enabled on the repository.~~ **Enabled on 18 December 2026**;
   the site builds and deploys, and <https://pathway-lod.github.io/intome> and
   every term page resolve.
3. ~~The placement pages cover 25 terms, where the MIPRIMO-era pages covered 66.~~
   **Closed on 18 December 2026.** Every row of `ontology_terms.csv` whose
   `action` is `reuse` and whose IRI is in the OBO library -- 42 terms -- is now
   seeded in `src/ontology/imports/*_terms.txt`, which took adding a PSI-MS
   import. The ontology carries 67 placed terms and 9,155 triples.
   **What is still only on paper:** the 71 rows whose `action` is `review` are
   undecided and were deliberately not added; and 32 rows name terms from SIO,
   EDAM, SWO, SKOS, EFO, PROV, RDF, WP, DCTERMS, CHEMINF, identifiers.org and
   AIO, which are not OBO-library ontologies and so cannot be pulled in as ODK
   import modules at all. Those need either a different import mechanism or a
   decision to cite them without importing.
4. **Four imported terms carry conflicting labels or definitions.** Several
   modules mirror the same class from different releases of its home ontology:
   `IAO:0000027` is *data entity* in `iao_import` and *data item* in the COB,
   ECO, OBI and STATO modules (and has three different definitions);
   `BFO:0000050` is *part of* and *part_of*, `BFO:0000051`
   *has part* and *has_part*, and `OBI:0000293` *has specified input* and
   *has_specified_input*. `make_term_diagrams.py` prints a warning
   for each and picks the alphabetically first so its output stays identical
   between builds, but the duplicate `rdfs:label` assertions are a defect in the
   release and should be resolved in the imports.
5. ~~The media type Pages serves `.ttl` with is unverified.~~ **Checked on
   18 December 2026 and correct**: Pages serves `text/turtle`,
   `application/ld+json`, `application/rdf+xml` and `application/n-triples` for
   the four serialisations. No institutional hosting is needed on these grounds.
6. **Authorship is provisional.** `CITATION.cff` carries the three co-leads of
   ELIXIR BioHackathon Europe 2026 Project 3, in the order
   `lod-pathways-community` lists them. Confirm with each person, and settle
   order, before the first release.
7. **The w3id pull request has not been opened.** The target is live now, which
   was the blocker, so `multiomics-prioritization/vocab/w3id/ids/intome/` can be
   contributed to `perma-id/w3id.org`. Until then
   `https://w3id.org/intome/` does not resolve, and every IRI the ontology mints
   is only reachable at the Pages URL.

## Licence and citation

The ontology is released under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); `LICENSE` holds the
canonical legal text as published by Creative Commons.

Note that the BioHackathon repository `lod-pathways-community` is **MIT**, which
suits code. CC BY 4.0 is the convention for an ontology, and is what the ODK
configuration and the namespace document already declare, so that is what is
used here. If a coauthor would rather the two repositories matched, that is a
decision to take before the first release, not after.

`CITATION.cff` carries the citation metadata. `version`, `date-released` and the
Zenodo DOI are filled in at the first release; the BioHackathon repository's own
DOI must not be reused, since it identifies that deposit rather than this one.
