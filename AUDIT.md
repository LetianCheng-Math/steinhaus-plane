# Proof audit

This is a research draft. The consistency tests check selected identities. An independent mathematical review of Proposition 2 is still needed. This file indicates how to try to find a gap.

## Revision record

In the [first draft](https://github.com/LetianCheng-Math/steinhaus-plane/tree/c3583cab252826531369601f128bc0080e87d47d) the single-annulus proof asserted that interpolation of the first two moments gives the required $L^{5/3}$ control. This does not follow from those two bounds alone. In the range $U\asymp r$, $t\asymp r^{-1/2}$, the available $L^1$ bound is of order $r^{1/2}$ and the $L^2$ bound is $r^{o(1)}$. The indicated interpolation permits a loss of $r^{1/10+o(1)}$. That loss would invalidate the claimed arbitrarily small power loss. This observation diagnoses a gap in the derivation, without giving a counterexample to the estimate itself.

The revised proof on page 12 bounds the actual pairing. Since $0\le g\le1$ and $\int g=a\le1$, the finite set of dyadic ranges costs at most $r^{o(1)}a^{1/2}$ by Cauchy–Schwarz whenever the second moment bound is $r^{o(1)}$. This suffices because $a^{1/2}\le a^{2/5}$. For the infinitely many very small scales it uses the minimum of the two bounds. The other ranges use (20). Only after these estimates do we integrate against the first center, gaining the remaining factor $a$.

The second change is to the definition of the count in (16). To remove the factor $r^{2\kappa}$ in the moment estimates for a single annulus, that count now explicitly requires $|\sqrt n-H|\ge r/3$. The original wider cutoff justified the weaker derivative estimate. Since both centers in a single annulus have norm at least $r/2$, the stronger restriction retains every relevant pair for large $r$.

The new argument uses the same unconditional external results as the first draft. The revised manuscript states $c=10^{-6}$ in the block estimate and gives the margins on page 15. The last implication also follows from Theorem 2 of [Kolountzakis and Wolff](https://doi.org/10.1112/S0025579300007750). That second implication shares Proposition 2 with the main argument and provides no independent verification of the proposition.

## 1. Quantifiers and reduction

Use Haar probability on rotations and Lebesgue measure on translations. Tonelli on a fundamental square gives area one. The angle average consists of the origin term and the operator $T$ of the paper. For $0\le g\le f$ we have $Tg=0$ a.e. on $E$. Every occurrence of that conclusion precedes smoothing of the test function. The proof does not require a boundary regularity hypothesis, existence of an interior point, or an a priori spatial moment.

## 2. Two different uses of Proposition 2

The estimate on a block has an absolute constant and a power error proportional to mass. To sum it use smooth localization and separated scales. The number of close partners of an index can be large but is bounded independently of the initial radius. At well-separated scales the mean-subtracted cross terms decay by the elementary disk discrepancy bound. Applying the local pairing gives the recursion with exponents $0.46$ and $7/3$. Their product exceeds one.

The single-annulus estimate has an arbitrarily small power loss in the radius and no additive error. Once a positive exponent $t$ is known, geometric summation absorbs this loss. For $t<2$ the supremum of the new exponents from the proof is

$$\frac{7t}{3(2-t)}.$$

This is strictly greater than $1.1t$. The strict parameter choices permit a finite number of steps past two. If an iteration lands at two, first decrease the exponent slightly.

On a compact ball the $L^1$ norm of a translation difference equals its squared $L^2$ norm because the values are zero and one. This fact enters both the doubling comparison and the last passage to distributional derivatives. For fixed truncation radius the Bessel multipliers give little-oh by dominated convergence. The bound on the omitted dyadic pieces tends to zero in units of the square root of the step size.

## 3. Which arithmetic result is needed

The input is **New Theorem 5** on page 377 of [Henriot's erratum](https://doi.org/10.1017/S0305004114000280) together with the notation of the [original paper](https://arxiv.org/abs/1102.1643). In a local probability involving two valuations, the corrected density requires zero valuation at a coordinate whose exponent is zero when the other exponent is positive. The proof only uses an upper bound.

For the two linear factors, a prime dividing the slope but not the shift can change a first-order Euler factor. In Lemma 3 that change is retained in $B_D$. When the prime divides the shift exactly once and is three modulo four, a surviving class must absorb another factor of that prime. Omitting the index of that progression would lose the cancellation used in Lemma 4. The zero shift and unusually large contents are estimated separately. For the exceptional contents the available margin is $\nu/4-3\theta>0$.

## 4. Geometric changes of variables

At fixed centers the determinant is $4Hd$. At fixed $x$ the singular pairs of directions form a null set. When a level is parametrized by its arclength, the derivative of the first squared radius is $4qHd/|\nabla F|$ in absolute value. The progression step $q$ cancels. Partial summation on the monotone pieces costs the continuous integral and one endpoint contribution per piece. A point level cannot contain a noncollinear solution.

If $W$ is small, the variable $s=q|z|^2-a_0 r^2$ sweeps a long interval across each rectangle. The large moment in the rectangle estimate is taken in the center variable, before using the smaller exponent $p=5/3$. The case $W<1$ has $q=a_0=1$. Here the sum over the resulting singularity converges because $p<2$.

## 5. Almost tangent pairs

Check the two signs of $\sqrt n-H$ independently. Squaring gives the same count, and the lower bound on its absolute value follows from the lower endpoint of the enlarged block. For a single annulus the second-moment estimate is used even at arbitrarily small distances. For the block only the last range is smoothed.

The third moment counts three distinct first coordinates. Single or double hits cost $O(r)$ on the range where there are fewer than three. For three or more, the cube of the count is bounded by an absolute multiple of the number of ordered distinct triples. The translated-grid argument bounds the count for fixed $n$ at increment scale $J$ by $O(J^{7/3}\log(2J))$. Keeping the $1/J$ from the length estimate for the first integer $m$ is essential.

Smoothing is imposed on the input to $T$ before forming the positive quadratic integral. The error from doing so is bounded by the local Fourier multiplier estimate. The small-distance majorant obtained after moving the smoothing in $z$ has cubed norm bounded by a constant times $r^{-1/6+20\sigma}$, with a strictly negative exponent. No lower cutoff on the distance between intersecting circles is imposed.

## 6. What the tests cover

The accompanying Python script checks exponent margins using rational arithmetic, verifies the intersection and Jacobian identities on integer samples, and checks both orientations of the prime-power restrictions. It tests exact coincidences, injectivity on blocks of consecutive residues, and near coincidences of nonsquare radii on both sides of the square root. The latter check encloses each square root using integer arithmetic. None of these calculations verifies an asymptotic estimate.
