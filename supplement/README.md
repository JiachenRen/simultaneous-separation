# Optimal simultaneous separation with restricted binary questions

Jiachen Ren · Southwest Petroleum University, China

[ORCID 0009-0003-6606-5413](https://orcid.org/0009-0003-6606-5413)

## Reproduce the checks

Extract the entire supplement. From the directory containing this guide, run the following commands with Python 3.9 or later and assertions enabled. Both tests use only the standard library.

```
python -B checks.py
python -B refinements.py
```

Compare the output with [verification.txt](verification.txt). On arXiv, the TeX file is one level above this guide. From the directory containing the TeX file, build the 4-page paper by running the following command twice with the packages listed in the source.

```
pdflatex -no-shell-escape -halt-on-error simultaneous-separation.tex
```

## Scope

The general proof is written. The tests use explicit finite question families and integer arithmetic. They give no efficient selection guarantee for a family presented implicitly.

- `checks.py` checks 21,324 one-step product comparisons, including deterministic coordinates. It runs 2,440 refinement rounds and verifies the rank inequality and the chosen signatures.
- `refinements.py` imports the routines in `checks.py`. It checks the coset choice, both successive rounds and the final splits on all 1,308 combinations of a partition and a nonempty family of binary questions on one to three labeled points. It takes a = 1 and uses the observed maximum part size in the second round. It also checks the four questions in the displayed example and all 45,760 three-question subfamilies.

## Rights

The author’s text is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The author’s Python scripts are available under the [Apache License 2.0](LICENSE). Third-party material retains its original terms.
