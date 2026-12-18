#!/usr/bin/env bash
# Build the published site: the four serialisations the w3id .htaccess expects,
# at the exact paths it redirects to, plus one page per term.
#
#   scripts/build_site.sh <release.owl> <version> <outdir>
#
# The w3id rules redirect:
#   https://w3id.org/intome/            -> <site>/intome.ttl|.jsonld|.rdf|.nt|index.html
#   https://w3id.org/intome/1.0.0       -> <site>/releases/1.0.0/
#   https://w3id.org/intome/Claim       -> <site>/Claim
# so every one of those paths must exist here. Changing a path means changing
# the .htaccess in the same week, or the namespace 404s.
set -euo pipefail

SRC="${1:?usage: build_site.sh <release.owl> <version> <outdir>}"
VERSION="${2:?missing version}"
OUT="${3:?missing outdir}"

command -v robot >/dev/null || { echo "robot not on PATH" >&2; exit 1; }

mkdir -p "$OUT/releases/$VERSION"

# The four serialisations, at the root and under the version.
#
# ROBOT's convert accepts only json, obo, ofn, omn, owl, owx and ttl. It has no
# N-Triples writer, and its `json` is OBO Graphs JSON rather than JSON-LD, which
# must not be served as application/ld+json. So ROBOT writes Turtle and RDF/XML
# and rdflib writes N-Triples and real JSON-LD from the Turtle.
for target in "$OUT" "$OUT/releases/$VERSION"; do
  robot convert --input "$SRC" --format ttl --output "$target/intome.ttl"
  robot convert --input "$SRC" --format owl --output "$target/intome.rdf"
  python3 scripts/serialize_rdf.py "$target/intome.ttl" \
          "$target/intome.nt" "$target/intome.jsonld"
done

# ODK sets the ontology IRI to https://w3id.org/intome/intome.owl and the import
# IRIs to https://w3id.org/intome/intome/imports/<id>_import.owl. The w3id term
# catch-all sends both of those here, so both must exist or every OWL tool that
# resolves an import gets a 404. Keep these paths in step with the Import(...)
# lines in src/ontology/intome-edit.owl.
robot convert --input "$SRC" --format owl --output "$OUT/intome.owl"
mkdir -p "$OUT/intome/imports"
for imp in src/ontology/imports/*_import.owl; do
  [ -e "$imp" ] || continue
  cp "$imp" "$OUT/intome/imports/$(basename "$imp")"
done

# The JSON-LD contexts and the worked examples, which records cite by IRI:
# https://w3id.org/intome/contexts/context.jsonld resolves through the w3id term
# catch-all to /contexts/context.jsonld here.
mkdir -p "$OUT/contexts" "$OUT/examples"
cp contexts/*.jsonld "$OUT/contexts/"
cp examples/*.jsonld "$OUT/examples/"

# One page per term, at /<LocalID>/index.html so that a static host answers the
# .htaccess term catch-all without server rules.
python3 scripts/make_term_pages.py "$OUT/intome.nt" "$OUT" "$VERSION"

# One placement page per term -- the term and all of its ancestors, as a diagram
# -- plus a single page showing all of them, at /term_placement/. Generated from
# the merged closure, so a diagram cannot disagree with the axioms it draws.
# Reads src/ontology/imports/*_terms.txt, so it must run from the repository root.
python3 scripts/make_term_diagrams.py "$OUT/intome.nt" "$OUT/term_placement"

echo "built $OUT for version $VERSION"
