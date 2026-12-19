# Literature and priority search

Search date 19 December 2026. This is a record of the scope of a search, with no claim to exhaustive coverage or priority.

## The precise question

The classical Steinhaus problem concerns meeting every isometric copy of the square lattice exactly once. [Goldstein and Mauldin](https://arxiv.org/abs/1304.8047) date the question to the late 1950s. The work here concerns the separate *measurable* version. The historical date of the classical problem should not be taken as an attribution of the measurable formulation to the same year.

- [Jackson and Mauldin, 2002](https://doi.org/10.1090/S0894-0347-02-00400-9) give the positive solution for arbitrary sets.
- [Kolountzakis and Wolff, 1999](https://doi.org/10.1112/S0025579300007750) prove nonexistence for measurable sets in dimensions at least three and a moment obstruction in the plane. See their Theorems 1 and 2 and the [author-hosted copy](https://eigen-space.org/ps/kw.pdf).
- [Kolountzakis and Papadimitrakis](https://arxiv.org/abs/math/0009207) give a further higher-dimensional argument and identify the two-dimensional problem.
- [Kolountzakis, 2016](https://arxiv.org/abs/1604.06454) treats a finite set and the one-dimensional integer lattice embedded in the plane. The square lattice has rank two.
- [Goldstein and Mauldin](https://arxiv.org/abs/1304.8047) study the three-dimensional question for arbitrary sets. The proposed result here has no implication for that question.
- [Functions with comparable integrals on all k-planes](https://arxiv.org/abs/2608.24128) deals with integrated constraints along affine planes. The rank-one Steinhaus consequence differs from the question studied here.

For the arithmetic estimate the relevant source is [Henriot's corrected theorem](https://doi.org/10.1017/S0305004114000280), read together with the [original definitions](https://arxiv.org/abs/1102.1643).

## What was searched

The search included public web and arXiv results, the OpenAlex citation lists of the works above by Kolountzakis and Wolff, Kolountzakis and Papadimitrakis, Jackson and Mauldin, and Goldstein and Mauldin, and GitHub repository, issue, and code searches. Search terms included “measurable Steinhaus”, “Steinhaus tiling problem”, the author combinations and the DOI of the 1999 paper.

The [branch inventory](literature/branches.tsv) contains 2,318 public branch tips across 19 selected repositories. Of these, 2,121 belong to grandchallenge/MATH-PROGRAMME. We checked the trees at the recorded commits, including non-default branches. Text and extracted PDF text were filtered by proximity of Steinhaus to terms including tiling, integer lattice, isometries, rotations and Mauldin. Multi-branch duplicates were collapsed by object ID within each repository. The scan classified 134,889 text objects and 1,665 PDFs. It skipped 1,880 other binary objects and one oversized object. Some branches moved while the search ran. A follow-up comparison checked changes to four tips outside the large catalogue, including the research branches in two of the closest collections.

The following distinctions affected the decision to work on this problem.

- [MathNotSlop](https://github.com/alexlegeartis/MathNotSlop) has a Steinhaus entry concerning a dense tetrahedral chain.
- [The dot-research branch of kiwi-math-slopdrop](https://github.com/aadrianvv/kiwi-math-slopdrop/tree/dot-research/research/major-open-problems-2026-12-16/arithmetic) discusses whether other planar lattices admit exact selectors.
- [The catalogue entry for problem 215](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/governance/erdos_compendium/editorial/0215.md) concerns the arbitrary-set result. The same distinction matters for [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/215.lean).
- [A square-packing literature note](https://github.com/evand/square-packing/blob/main/notes/wishlist-literature-2026-10-03.md) discusses the Fourier obstruction in a related context.

The search did not identify a prior complete proof for measurable square-lattice tilings in the plane. Search indexing, branch selection, changes to tips, archived material, image-only formulas, language and unpublished work all limit this conclusion. The inventory records snapshots of branch heads, not complete repository histories.
