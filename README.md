# Optimal simultaneous separation with restricted binary questions

[**Jiachen Ren**](https://orcid.org/0009-0003-6606-5413) · Southwest Petroleum University, China · 2026

[Read the paper (PDF)](https://zenodo.org/records/25228397/files/simultaneous-separation.pdf?download=1) · [Zenodo DOI 10.5281/zenodo.25228397](https://doi.org/10.5281/zenodo.25228397) · [Download v1.0.0](https://github.com/JiachenRen/simultaneous-separation/releases/tag/v1.0.0) · [BibTeX](CITATION.bib)

A single list of yes-or-no questions must distinguish all distinguishable pairs within every block. If blocks have size at most $N$ and a fraction $2^{-h}$ of the questions are available, the paper bounds the list length by $\lceil\log_2 N\rceil + h + O(\sqrt{h\log_2(h+2)}+1)$, independently of the number of blocks.

> [!IMPORTANT]
> **Citation required.** If you use this work in research, a publication, a presentation or software, you must cite **Jiachen Ren** and link the [Zenodo DOI](https://doi.org/10.5281/zenodo.25228397). Use [BibTeX](CITATION.bib) or GitHub’s **Cite this repository** button.

## Reading the proof

[Main theorem](supplement/simultaneous-separation.tex#L94) · [Manuscript source](supplement/simultaneous-separation.tex) · [Supplement guide](supplement/README.md) · [Verification log](supplement/verification.txt)

The two scripts check finite refinement steps and explicit examples. The uniform length bound uses a written proof. It makes no efficiency claim for finding questions when the family is given implicitly.

## Reproduce the checks

Run the finite checks from the repository root with Python 3.9 or later and assertions enabled. They use the standard library. Compare the results with the [published output](supplement/verification.txt).

```sh
python -B -X utf8 supplement/checks.py
python -B -X utf8 supplement/refinements.py
```

## Verify the archive

The [release](https://github.com/JiachenRen/simultaneous-separation/releases/tag/v1.0.0) includes the original Zenodo PDF and ZIP. All 6 files in [supplement/](supplement/) retain their archived paths and bytes. GitHub’s generated source archives also include the repository documentation.

Run `python -B scripts/verify.py` from the repository root to download both files from Zenodo, check their SHA-256 digests and compare every ZIP member with the checkout. The script writes no files. For an offline check, place `simultaneous-separation.pdf` and `simultaneous-separation-supplement.zip` in one directory and run `python -B scripts/verify.py --from-dir PATH` with that directory.

## Credit and licensing

Jiachen Ren (2026). *Optimal simultaneous separation with restricted binary questions*. Zenodo, preprint. [https://doi.org/10.5281/zenodo.25228397](https://doi.org/10.5281/zenodo.25228397) · [Citation metadata](CITATION.cff)

The author supplied the main mathematical ideas. AI assisted with proofs, literature review, writing and computational checks.

The author’s text is licensed under [CC BY 4.0](LICENSE-CC-BY). When sharing it, credit Jiachen Ren, link the [source](https://doi.org/10.5281/zenodo.25228397) and [license](https://creativecommons.org/licenses/by/4.0/), and indicate changes. The author’s code is licensed under the [Apache License 2.0](LICENSE). Retain applicable [notices](NOTICE) when redistributing it. Third-party material retains its own terms. The scholarly citation policy leaves the license terms unchanged.
