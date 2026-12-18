#!/usr/bin/env python3
"""Write the serialisations ROBOT cannot.

ROBOT's convert accepts only json, obo, ofn, omn, owl, owx and ttl. It has no
N-Triples writer, and its `json` is OBO Graphs JSON, which is *not* JSON-LD and
must not be served as application/ld+json. Both of those are published by the
w3id content-negotiation rules, so they are produced here from the Turtle that
ROBOT does write.

    serialize_rdf.py <input.ttl> <out.nt> <out.jsonld>
"""
import sys
from pathlib import Path

from rdflib import Graph


def main(src: Path, nt: Path, jsonld: Path) -> int:
    g = Graph()
    g.parse(src, format="turtle")
    g.serialize(destination=nt, format="nt", encoding="utf-8")
    g.serialize(destination=jsonld, format="json-ld", auto_compact=True)
    print(f"{len(g)} triples -> {nt.name}, {jsonld.name}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        raise SystemExit(2)
    raise SystemExit(main(*(Path(a) for a in sys.argv[1:4])))
