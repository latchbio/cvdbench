# Heart-biopsy typing runs

- `typing_runs.csv` holds mass-spectrometry runs of six heart-biopsy specimens (H1 to H6) from the public dataset of a reference laboratory's amyloid typing service.
- Each column `Hn_runNN` is one data-dependent acquisition run of specimen Hn. A specimen was run between 2 and 14 times, on the same or on different days; runs are numbered in order of acquisition. Every run of these specimens in the public dataset is included.
- Rows are proteins (UniProt accession, gene, protein name). Values are normalised spectral counts: each run sums to 1 over all proteins the laboratory's database search reported. Proteins not seen in any of these runs are left out.
- The public dataset holds no stain, immunohistochemistry or clinical information for these specimens.
