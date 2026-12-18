# Term placement in IntOmE

One page per term: where the term sits in the IntOmE ontology, as a
diagram of the term and all its ancestors. Arrows point from a term to
its parent (*is a* for classes, *sub-property of* for relations).

All diagrams on one page, with search and a filter by source:
<https://pathway-lod.github.io/intome/term_placement/>

Generated from the merged ontology by `scripts/make_term_diagrams.py`;
do not edit by hand. Imported terms keep only their parents, not their
other axioms.

| Term | ID | Kind | Source | Parent(s) |
|---|---|---|---|---|
| [annotates feature](INTOME_0000013.md) | INTOME:0000013 | relation | IntOmE (new term) | IAO:0000136 |
| [annotation tool run](INTOME_0000010.md) | INTOME:0000010 | class | IntOmE (new term) | OBI:0200000, INTOME:0000007 |
| [claim](INTOME_0000001.md) | INTOME:0000001 | class | IntOmE (new term) | IAO:0000030 |
| [consensus annotation run](INTOME_0000011.md) | INTOME:0000011 | class | IntOmE (new term) | OBI:0200000, INTOME:0000007 |
| [gene-metabolite association](INTOME_0000002.md) | INTOME:0000002 | class | IntOmE (new term) | INTOME:0000001 |
| [has MIBiG match evidence](INTOME_0000016.md) | INTOME:0000016 | relation | IntOmE (new term) | RO:0002558 |
| [has parameter file](INTOME_0000015.md) | INTOME:0000015 | relation | IntOmE (new term) | OBI:0000293 |
| [Mass2Motif](INTOME_0000006.md) | INTOME:0000006 | class | IntOmE (new term) | IAO:0000027 |
| [MEANtools run](INTOME_0000009.md) | INTOME:0000009 | class | IntOmE (new term) | OBI:0200000, INTOME:0000007 |
| [metabolite annotation](INTOME_0000003.md) | INTOME:0000003 | class | IntOmE (new term) | INTOME:0000001 |
| [metabolite feature](INTOME_0000005.md) | INTOME:0000005 | class | IntOmE (new term) | IAO:0000109 |
| [part of dataset](INTOME_0000014.md) | INTOME:0000014 | relation | IntOmE (new term) | BFO:0000050 |
| [pathway membership claim](INTOME_0000004.md) | INTOME:0000004 | class | IntOmE (new term) | INTOME:0000001 |
| [PlantCyc curation](INTOME_0000012.md) | INTOME:0000012 | class | IntOmE (new term) | INTOME:0000007 |
| [plantiSMASH run](INTOME_0000008.md) | INTOME:0000008 | class | IntOmE (new term) | OBI:0200000, INTOME:0000007 |
| [run](INTOME_0000007.md) | INTOME:0000007 | class | IntOmE (new term) | COB:0000035 |
| [completely executed planned process](COB_0000035.md) | COB:0000035 | class | COB | COB:0000082, BFO:0000015 |
| [data entity](IAO_0000027.md) | IAO:0000027 | class | IAO | IAO:0000030 |
| [data transformation](OBI_0200000.md) | OBI:0200000 | class | OBI | COB:0000035, OBI:0000011 |
| [has evidence](RO_0002558.md) | RO:0002558 | relation | RO | RO:0002616 |
| [has specified input](OBI_0000293.md) | OBI:0000293 | relation | OBI | RO:0000057 |
| [information content entity](IAO_0000030.md) | IAO:0000030 | class | IAO | BFO:0000031 |
| [is about](IAO_0000136.md) | IAO:0000136 | relation | IAO | — |
| [measurement datum](IAO_0000109.md) | IAO:0000109 | class | IAO | IAO:0000027 |
| [part of](BFO_0000050.md) | BFO:0000050 | relation | BFO | RO:0002131 |
