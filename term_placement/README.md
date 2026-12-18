# Term placement in IntOmE

One page per term: where the term sits in the IntOmE ontology, as a
diagram of the term and all its ancestors. Arrows point from a term to
its parent (*is a* for classes, *sub-property of* for relations).

All diagrams on one page, with a dropdown of every term, a search
box and a filter by source ontology:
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
| [author statement supported by traceable reference used in manual assertion](ECO_0000304.md) | ECO:0000304 | class | ECO | ECO:0000033, ECO:0000302 |
| [automatically integrated combinatorial computational evidence used in automatic assertion](ECO_0007653.md) | ECO:0007653 | class | ECO | ECO:0007651, ECO:0000053, ECO:0007679 |
| [Benjamini and Hochberg false discovery rate correction method](OBI_0200036.md) | OBI:0200036 | class | OBI | OBI:0200163 |
| [biosynthetic_gene_cluster](SO_0002357.md) | SO:0002357 | class | SO | SO:0001411 |
| [combinatorial computational evidence used in automatic assertion](ECO_0007679.md) | ECO:0007679 | class | ECO | ECO:0007677, ECO:0000213 |
| [completely executed planned process](COB_0000035.md) | COB:0000035 | class | COB | COB:0000082, BFO:0000015 |
| [computational evidence used in automatic assertion](ECO_0007669.md) | ECO:0007669 | class | ECO | ECO:0007672, ECO:0000501 |
| [curator inference used in manual assertion](ECO_0000305.md) | ECO:0000305 | class | ECO | ECO:0000205, ECO:0007751 |
| [data entity](IAO_0000027.md) | IAO:0000027 | class | IAO | IAO:0000030 |
| [data transformation](OBI_0200000.md) | OBI:0200000 | class | OBI | COB:0000035, OBI:0000011 |
| [data-dependent acquisition](MS_1003221.md) | MS:1003221 | class | MS | MS:1003213, MS:1003214 |
| [direct assay evidence used in manual assertion](ECO_0000314.md) | ECO:0000314 | class | ECO | ECO:0000002, ECO:0000269 |
| [evidence](ECO_0000000.md) | ECO:0000000 | class | ECO | — |
| [experimental evidence](ECO_0000006.md) | ECO:0000006 | class | ECO | ECO:0000000 |
| [expression pattern evidence used in manual assertion](ECO_0000270.md) | ECO:0000270 | class | ECO | ECO:0000269, ECO:0000008 |
| [FPKM-fragments per kilobase of transcript per million fragments mapped](STATO_0000172.md) | STATO:0000172 | class | STATO | STATO:0000047 |
| [genomic context evidence used in automatic assertion](ECO_0007327.md) | ECO:0007327 | class | ECO | ECO:0000177, ECO:0000251 |
| [has evidence](RO_0002558.md) | RO:0002558 | relation | RO | RO:0002616 |
| [has part](BFO_0000051.md) | BFO:0000051 | relation | BFO | RO:0002131 |
| [has specified input](OBI_0000293.md) | OBI:0000293 | relation | OBI | RO:0000057 |
| [higher energy beam-type collision-induced dissociation](MS_1002481.md) | MS:1002481 | class | MS | MS:1000422 |
| [information content entity](IAO_0000030.md) | IAO:0000030 | class | IAO | BFO:0000031 |
| [instrument model](MS_1000031.md) | MS:1000031 | class | MS | — |
| [is about](IAO_0000136.md) | IAO:0000136 | relation | IAO | — |
| [liquid chromatography coupled with tandem mass spectrometry evidence](ECO_0001580.md) | ECO:0001580 | class | ECO | ECO:0001096 |
| [mass resolution](MS_1000011.md) | MS:1000011 | class | MS | MS:1000503 |
| [match to sequence model evidence used in automatic assertion](ECO_0000256.md) | ECO:0000256 | class | ECO | ECO:0000202, ECO:0000249 |
| [measurement datum](IAO_0000109.md) | IAO:0000109 | class | IAO | IAO:0000027 |
| [mzmine](MS_1002342.md) | MS:1002342 | class | MS | MS:1001456, MS:1001457 |
| [negative polarity acquisition](MS_1000076.md) | MS:1000076 | class | MS | MS:1003776 |
| [negative scan](MS_1000129.md) | MS:1000129 | class | MS | MS:1000808, MS:1000465 |
| [normalized collision energy](MS_1000138.md) | MS:1000138 | class | MS | MS:1000510 |
| [Orbitrap Exploris 120](MS_1003095.md) | MS:1003095 | class | MS | MS:1003769, MS:1000494 |
| [p-value](OBI_0000175.md) | OBI:0000175 | class | OBI | OBI:0000071 |
| [part of](BFO_0000050.md) | BFO:0000050 | relation | BFO | RO:0002131 |
| [Pearson's correlation coefficient](STATO_0000280.md) | STATO:0000280 | class | STATO | STATO:0000142 |
| [plant structure](PO_0009011.md) | PO:0009011 | class | PO | PO:0025131 |
| [positive polarity acquisition](MS_1000077.md) | MS:1000077 | class | MS | MS:1003776 |
| [positive scan](MS_1000130.md) | MS:1000130 | class | MS | MS:1000808, MS:1000465 |
| [RNA sequencing assay](OBI_0001177.md) | OBI:0001177 | class | OBI | OBI:0600047 |
| [RNA-sequencing evidence used in automatic assertion](ECO_0006069.md) | ECO:0006069 | class | ECO | ECO:0000295, ECO:0007303 |
| [RPKM-reads per kilobase of transcript per million fragments mapped](STATO_0000206.md) | STATO:0000206 | class | STATO | STATO:0000047 |
| [scan polarity](MS_1000465.md) | MS:1000465 | class | MS | — |
| [scan window lower limit](MS_1000501.md) | MS:1000501 | class | MS | MS:1000549 |
| [scan window upper limit](MS_1000500.md) | MS:1000500 | class | MS | MS:1000549 |
| [sequence orthology evidence used in manual assertion](ECO_0000266.md) | ECO:0000266 | class | ECO | ECO:0000201, ECO:0000250 |
| [sequence read count](STATO_0000064.md) | STATO:0000064 | class | STATO | STATO:0000047 |
| [sequence similarity evidence used in automatic assertion](ECO_0000249.md) | ECO:0000249 | class | ECO | ECO:0007669, ECO:0000044, ECO:0000251 |
| [TPM-transcript per million](STATO_0000589.md) | STATO:0000589 | class | STATO | STATO:0000047 |
| [Wald statistic](STATO_0000584.md) | STATO:0000584 | class | STATO | STATO:0000039 |
| [z-score](STATO_0000104.md) | STATO:0000104 | class | STATO | STATO:0000609 |
