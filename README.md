# IntOmE — Integrative Omics Evidence

An integrative, BFO-rooted ontology for multi-omics evidence in plant specialized
metabolism. Every local and reused term resolves to a single hierarchy rooted in
BFO.

**Namespace IRI: `https://w3id.org/intome/`** — not this repository's URL, and
not the GitHub Pages URL. Those are hosting; the IRI is the identifier, and it is
served through [w3id.org](https://w3id.org/) so that hosting can change without
breaking anything already published.

**Status: scaffold, drafted 17 December 2026.** Not released, and the IRI does
not resolve yet. See *What is not done* below before relying on anything here.

## How the pieces fit

```
https://w3id.org/intome/           the IRI, in papers and in triples
        |  303, negotiated on Accept by the w3id .htaccess
        v
https://pathway-lod.github.io/intome/   this repo's Pages site
        |
        +-- index.html          the namespace document (docs/index.html)
        +-- intome.ttl|.jsonld|.rdf|.nt   the four serialisations
        +-- releases/<version>/           the same, per release
        +-- <TermID>/index.html           one page per term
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
| `src/ontology/intome-seed.ttl` | the local term placements, for review | by hand |
| `src/ontology/intome-edit.owl` | the canonical edit file | `odk seed` |
| `Makefile`, `run.sh`, `imports/` | build, imports, QC targets | `odk seed` |
| `scripts/build_site.sh` | the four serialisations at the published paths | by hand |
| `scripts/make_term_pages.py` | one HTML page per term | by hand |
| `docs/index.html` | the namespace document | by hand |
| `.github/workflows/pages.yml` | build and deploy the site | by hand |
| `.github/workflows/qc.yml` | ROBOT report on every change | by hand |

## Seeding the ODK project

The ODK generates the build system; it is not committed by hand.

```sh
docker run -v $PWD:/work -w /work obolibrary/odkfull \
  /tools/odk.py seed --config src/ontology/intome-odk.yaml
```

Then carry the placements in `src/ontology/intome-seed.ttl` into the generated
edit file.

## Releasing

1. Tag and publish a GitHub release, `v<major>.<minor>.<patch>`.
2. The `pages` workflow builds the site, writes `releases/<version>/`, and checks
   every path the w3id rules expect before deploying.
3. Archive the release to Zenodo for a citable DOI.

## What is not done

1. **The ODK project is not seeded.** Everything in the table above marked
   `odk seed` is absent, so nothing builds yet.
2. **Only 3 of the 16 local placements are written down** here — *claim* under
   `IAO:0000030`, *run* under `COB:0000035`, *part of dataset* under
   `BFO:0000050`. The other 13 must be carried across from the specification and
   **must not be invented**.
3. **Pages is not enabled** on the repository, so no site exists and the w3id
   pull request cannot be opened — a reviewer checks that the target resolves.
4. **The media type that Pages serves `.ttl` with is unverified.** It may be
   `application/octet-stream` rather than `text/turtle`, since `.ttl` is not in
   its known-types list. Check on first deploy with
   `curl -sI https://pathway-lod.github.io/intome/intome.ttl`. If it matters to a
   consumer, that is the one real argument for institutional hosting — and w3id
   makes switching to it a one-line change.
5. **Authorship is provisional.** `CITATION.cff` carries the three co-leads of
   ELIXIR BioHackathon Europe 2026 Project 3, in the order
   `lod-pathways-community` lists them. Confirm with each person, and settle
   order, before the first release.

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
