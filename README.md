# The measurable Steinhaus tiling problem in the plane

**Letian Cheng · Research draft · 19 December 2026**

[Read the 15-page revised manuscript](output/pdf/paper.pdf) · [Proof audit](AUDIT.md) · [Literature search](LITERATURE.md) · [Consistency tests](check.py)

This repository proposes a negative answer to the measurable planar Steinhaus problem. The proof uses unconditional results. It has not been peer reviewed. The main estimates to check are on pages 5–14. Page 15 records the exponent margins and a second way of obtaining the last contradiction.

## Revision of the proof

The first draft did not justify the interpolation used for the single-annulus estimate. Section 5.3 now pairs the counting function directly with the input. Section 5 distinguishes the two radial cutoffs and proves the triple count by two integer injections. The block estimate now states an explicit exponent. [Details of the repair and residual review points](AUDIT.md) are included.

## What the result would settle

Can a Lebesgue measurable subset of the plane meet a translated and rotated square lattice in exactly one point for almost every placement? The proposed theorem rules out even that almost-everywhere version. It would follow that every exact Steinhaus set for the square lattice is nonmeasurable.

[Jackson and Mauldin](https://doi.org/10.1090/S0894-0347-02-00400-9) proved existence when arbitrary sets are allowed. [Kolountzakis and Wolff](https://doi.org/10.1112/S0025579300007750) treated the higher-dimensional measurable problem and proved a necessary condition on how slowly the area of a planar example must decay at infinity.

## Argument

Averaging over rotations turns the tiling identity into a sum of circular averages, weighted by the number of representations of each integer as a sum of two squares. The contribution of any distant part of a putative tile vanishes on the whole tile.

The proposed proof controls how much that contribution can concentrate in a fixed disk. Two families of circles have large intersection weights near tangencies. The argument groups other intersections by an integer linear combination of the squared radii and bounds the most singular part by counting triples of near coincidences. The resulting estimates imply some power decay of the area at infinity. Repeated use of the estimates gives decay of exponent greater than two, leading to a vanishing distributional gradient.

## Files and reproduction

- [Main argument](argument.tex) gives the analytic implications of Proposition 2.
- [Arithmetic](arithmetic.tex) uses the corrected short-interval estimate of Henriot.
- [Circle intersections](circles.tex) gives the estimates away from tangency.
- [Near tangencies](tangency.tex) includes the third-moment count and smoothing argument.
- [Exponent checks](checks.tex) lists the savings used in the block estimate.

Run `python check.py` with Python 3.10 or later. It uses the standard library. To rebuild the PDF, install pdfLaTeX with Latin Modern, the AMS packages, microtype, geometry, xcolor and hyperref, then install the Python packages pypdf, reportlab and PyMuPDF. Run `python build.py` from the project directory. The build checks internal destinations and external links, page count and text bounds.
