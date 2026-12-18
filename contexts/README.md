# JSON-LD contexts

`context.jsonld` lets a depositor send an evidence record as ordinary JSON and
have it be RDF. Published at **`https://w3id.org/intome/contexts/context.jsonld`**;
`../examples/claim-example.jsonld` is a worked record.

It covers the core pattern --- a claim, the evidence it carries, and the run that
produced that evidence --- with IntOmE terms for the claim and the run, and
public terms for everything else: SIO for *has evidence*, PROV-O for the run,
ECO for evidence types, SWO for software version, STATO and OBI for statistics,
MS and MSIO for spectrometry, PO, SO, EFO, CHEMINF and the WikiPathways WP
vocabulary for the rest. Every IRI is taken from the `iri` column of
`specification/ontology_terms.csv` in `lod-pathways-community`, not from memory.

## What it deliberately leaves out

The specification records **49 local terms**, and IntOmE has minted **3**. Keys
for the other local terms are **absent rather than guessed**, because inventing
an IRI under this namespace would mint a term that review has not agreed. The
ones a real record will miss first:

| Needed for | Not yet mintable |
|---|---|
| anchoring | `anchoredInPathway`, `anchoredToMetabolite`, `anchorTier`, `anchoredSide`, `geneAnchorTier`, `metaboliteAnchorTier` |
| provenance of annotations | `originalEvidenceCode`, `software`, `genomeAssembly` |
| metabolite identity | `MetaboliteFeature`, `MetaboliteAnnotation`, `featureId`, `matchLevel`, `candidateCount`, `massErrorPpm` |
| tool scores | `siriusConfidenceApprox`, `ms2queryModelScore`, `dreamsSimilarity`, `agreementScore` |
| differential results | `log2FoldChange`, `adjustedPValue`, `contrast` |

Until those are minted, a record needing them either omits them or carries them
in its own namespace. **Do not** write `https://w3id.org/intome/anchorTier` and
hope: nothing resolves there, and it would collide with the numeric identifier
convention this ontology uses.

## Conventions

- `id` and `type` alias `@id` and `@type`, so records read as plain JSON.
- `evidenceType` is `@type` with `"@type": "@vocab"`, so a record can say
  `"type": "directAssayEvidence"` and get `ECO:0000314`.
- Numeric keys carry `xsd:double` or `xsd:integer`, and `generatedAtTime`
  carries `xsd:dateTime`, so values are typed without the record saying so.
- Term IRIs are numeric (`intome:INTOME_0000001`); the readable keys live only
  in this context, which is the layer allowed to be human-friendly.

## Checking a record

```sh
pip install rdflib
python3 -c "
from rdflib import Graph
g = Graph(); g.parse('examples/claim-example.jsonld', format='json-ld')
print(len(g), 'triples')
for t in g: print(t)
"
```
