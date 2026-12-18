# Selecting records by entanglement and redundant readout

## Abstract

We give a test using only the pure state, its site factors and the copies of the single observable being tested. The test samples tripartitions biased toward low entanglement. It asks whether individual copies usually survive intact and whether all three parts can usually read the outcome. All passing observables admit one simultaneous branch decomposition. We prove atomicity even for infinite families in a Hilbert tensor product and exhibit incompatible records of arbitrarily high redundancy for which the test selects a logical observable requiring arbitrarily many sites to read. We also distinguish maximality under an individual criterion from unrestricted maximality. No intrinsic, basis-independent rule can ensure the latter on every input. For finitely many sites, a separate construction below treats maximality under symmetry and explains what an external frame changes. The individual criterion itself allows arbitrary site counts and arbitrary site Hilbert spaces in the tensor product setting specified below.

## Relation to earlier criteria

Riedel's [spatial redundancy theorem](https://arxiv.org/abs/1608.05377) supplies the finite non-pair-covering argument and the motivating counterexamples. We give the argument explicitly below. The design question concerns how to guarantee its hypothesis with a test of one observable at a time. Random partitions have been used to measure consensus for a designated system and its environment by [Chisholm, Innocenti and Palma](https://arxiv.org/abs/2211.09150). Here the random division covers all sites. Its entanglement weight, the separate intactness test for **each** copy, and a common probability threshold ensure that every required triple of events has positive intersection, yielding disjoint readout regions. In the separate optimization, orthogonality on the two sides of any one cut is related to [local orthogonality](https://arxiv.org/abs/1310.4473). The separating cut may vary across pairs, and a graph test accounts for which outcome labels extend consistently to all components.

## Individual criterion

Use a unit vector $\psi$ in the tensor product over the sites. A recorded observable specifies at least two mutually disjoint nonempty copy regions with projective resolutions of the identity indexed by common labels. For each label all its projectors give the same vector on $\psi$. As usual the resolutions are discrete, with any cardinality of labels and strong sums to the identity. All designated copies matter. A joint decomposition is an orthogonal sum $\psi=\sum_s b_s$ of nonzero vectors, with one vector per distinct full outcome tuple. Every copy projects the corresponding vector to itself for the indicated label and to zero otherwise. Zero vectors can be omitted from a joint sum. The projector conditions still apply to every specified label.

Draw independent uniform colors in $\{1,2,3\}$ at the sites. For the color classes $C_h$, reweight the law by
$$
 w=\prod_{h=1}^3\operatorname{tr}(\rho_{C_h}^2),
 \qquad \rho_C=\operatorname{tr}_{C^c}|\psi\rangle\langle\psi|,
$$
dividing by the expectation of $w$. Each factor is positive and at most one, with purity one for the empty cell. Write $\nu$ for this law. The cost in the exponential weight is the sum of the three order-two Rényi entropies. It favors divisions that preserve internally entangled systems. Each purity is a swap expectation on two copies of the state, as follows by contracting the two indices on that subsystem. The law respects changes of local bases and permutations of like sites.

For one observable require both conditions.

* For **each** copy on region $F$, the probability that $F$ lies entirely inside some one cell exceeds $2/3$.
* With probability exceeding $2/3$, all three cells each contain an entire copy. For infinitely many copies require this for some finite list of them.

Thus individual readouts usually remain intact, and three separate observers can usually each learn the outcome. Three observers allow the loss of two cells. The strict threshold ensures that any three required events occur together with positive probability. Because copy regions are nonempty, every copy acts on a nontrivial spatial subsystem (excluding degenerate empty-region records paired with global full-system projectors). There is no length input or comparison against other recorded observables.

In the terminology of Riedel, [*Classical Branch Structure from Spatial Redundancy in a Many-Body Wave Function*](https://arxiv.org/abs/1608.05377), discussion following the pair-covering definition, the goal is an individual criterion guaranteeing mutual compatibility. Here the unique greatest family subject to this criterion is **all** the passing observables. We prove this below. Maximality among all records including rejected ones is addressed separately.

For finite systems the law is a finite sum. For the infinite extension use the usual Hilbert tensor product with elementary product vectors of dense linear span and the corresponding bipartite regroupings. Use the completed product probability law. In an incomplete product based on a reference vector, finite-site modifications approximate the state, so purity is measurable by norm continuity, which also follows from the swap formula. The same holds in the complete von Neumann product. For two normalized elementary tensors each restricted overlap on a cell or its complement is the product of the corresponding local overlaps $z_i$, with the zero convention if $\sum_i|1-z_i|$ on the restriction diverges. If the full sum converges only countably many terms differ from one. If it diverges choose a countable subcollection with divergent sum. Almost surely its restriction to a random cell, or to the complement of that cell, also diverges. Indeed for $a_i=|1-z_i|\in[0,2]$ the expectation of the exponential of the negative restricted partial sum is $\prod_i(1-p(1-e^{-a_i}))$, with inclusion probability $p=1/3$ or $2/3$. It tends to zero since $1-e^{-a_i}\ge(1-e^{-2})a_i/2$. This proves measurability up to null sets. Purities of finite linear combinations use only finitely many such overlaps. Infinite regions have monochromatic probability zero by considering a countably infinite subset. No finite bound on the sizes of passing regions is imposed.

## Compatibility of finite lists

For any two copies $F,F'$ of a passing observable and another passing observable, the three events that $F$ stays intact, $F'$ stays intact and the second observable is readable in all cells have intersection of positive probability by the union bound. A cell unused by both contains a copy of the second observable disjoint from $F\cup F'$. This is Riedel's non-pair-covering condition.

Choose an outcome for each member of a finite list of distinct passing observables. A product of the corresponding projectors on $\psi$ is independent of ordering and copy choice. For one observable this is the definition. Inductively, for a fixed leftmost projector the suffix vector is independent of all choices. To replace the leftmost copy $F$ by $F'$, realize each suffix projector on a region disjoint from both. Commute the leftmost one to the right, replace it on $\psi$, and commute it back. Thus the leftmost copy is immaterial. To change the leftmost observable from $A$ to $B$, put $B$ first in the suffix on a copy disjoint from the chosen $A$ copy and interchange them. This proves the induction.

The nonzero product vectors are simultaneous eigenvectors of every designated copy since any one of them can be used leftmost. They are mutually orthogonal and sum to $\psi$ by successive resolutions of the identity. Only countably many outcomes of any one observable have positive probability on $\psi$ and the others give zero by moving their projector rightmost. Products also recover these vectors from any joint decomposition by projecting onto the indicated tuple. In particular adding observables refines the components, with squared norms adding under coarse graining.

## Why a sum of branches exists for arbitrary families

Finite consistency alone could give a diffuse joint law. We rule this out. For any finite list write $X=(X_1,\ldots,X_m)$ for its tuple with probabilities $P(x)$ equal to the squared norms just obtained. We first prove
$$
 \forall\eta>0\quad\exists t>0\quad \sup_{\rm lists} \Pr\{-\log P(X)>t\}<\eta .
$$

For a fixed coloring let $J$ consist of the indices readable in all cells using their respective finite witnesses in the rule. The coarser components for $X_J$ lie in matched orthogonal subspaces on $C_1$ and its complement. Indeed for each index take a copy in cell one and one in cell two. For each tuple intersect the corresponding projector ranges on each side. Distinct tuples have orthogonal intersections on each side. Thus the reduced density on cell one is block diagonal, with block masses precisely the positive probabilities $P_J(y)$.

For every $\epsilon>0$, choose a sum of $R$ elementary tensors within $\sqrt\epsilon$ in norm of $\psi$. For **every** coloring the left factors of this sum span a space of dimension at most $R$, whose projection captures at least $1-\epsilon$ of the reduced trace. Each block of mass below $e^{-s}$ has operator norm at most $e^{-s}$. The direct sum of those blocks contributes at most $R e^{-s}$ to this projection. Consequently
$$
 \Pr\{-\log P_J(X_J)>s\}\le\epsilon+R e^{-s}.
$$

Draw the coloring independently of $X$. Set $a_j=-\log P(X_j\mid X_{<j})$ on positive-probability tuples, $S=\sum_j a_j$ and $T_J=\sum_{j\in J}a_j$. For fixed $x$, $0\le T_J\le S$ and $\mathbb E_\nu T_J\ge 2S/3$, whence $\nu\{T_J>S/3\}\ge1/2$ if $S>0$. For fixed $J$,
$$
 \mathbb E_X\big[P_J(X_J)e^{T_J}\big]
 =\sum_{x:P(x)>0}P_J(x_J)
    \prod_{j\notin J}P(x_j\mid x_{<j})\le1 .
$$
Indeed for each specified $x_J$, freely sampling the omitted coordinates in order, inserting the specified values at their turns, gives at most unit total probability on the positive paths. Hence except on probability at most $e^{-s}$, $T_J\le-\log P_J(X_J)+s$. Combining the estimates for $s>0$ gives
$$
 \tfrac12\Pr\{S>6s\}\le\Pr\{T_J>2s\}
 \le\epsilon+(R+1)e^{-s}.
$$
This proves the uniform bound since $S=-\log P(X)$, first making $\epsilon$ small and then increasing $s$.

For a countable family take successive finite prefixes. For any infinite label path the corresponding prefix vectors converge in norm, since a squared distance between nested vectors is the difference of their squared norms. Distinct paths have orthogonal limits. For any $\eta>0$ choose $\delta>0$ by the uniform bound so that at every depth the nodes of mass at least $\delta$ have total mass at least $1-\eta$. These nodes form a tree of width at most $1/\delta$. At each fixed depth the nodes with descendants arbitrarily far down have mass at least $1-\eta$ in total, by projecting deep levels to that depth and using finiteness there. Each such node lies on an infinite path by finite branching. There are at most $1/\delta$ such paths, since finitely many distinct paths eventually separate. Passing to their limits gives total mass at least $1-\eta$. Thus all nonzero limit vectors $b_s$ together have total squared norm one. Their sum is $\psi$ because $\langle b_s,\psi\rangle=\|b_s\|^2$ and they are orthogonal. They are simultaneous eigenvectors by closedness of the projector ranges. The collision sum $\sum_s\|b_s\|^4$ is the limit of the prefix collision sums. Indeed finite collections of paths of total mass arbitrarily close to one eventually have distinct prefixes with masses converging to the corresponding path masses, leaving arbitrarily small remaining mass.

Finally take the infimum of collision sums over all finite subfamilies. Choose a sequence approaching it and take the union, a countable family attaining the infimum by refinement monotonicity and the prefix limit. Adjoining any one further passing observable again gives a countable family, with collision sum at least that infimum. Its decomposition refines the previous one by projecting onto successive old prefixes and taking limits. Splitting even one positive mass into two or more positive pieces would strictly decrease the collision sum. Thus each old vector is already an eigenvector with consistent label for every copy of the new observable. This holds for each addition separately, proving the claim for the entire family. Any other joint sum must give the same vectors after grouping by the countable subfamily's labels, by the prefix projection argument. As each grouped vector already has definite outcomes for all observables, orthogonality leaves no further nonzero splitting by different labels. The decomposition is unique, always grouping equal full labels.

## Large readouts and incompatible scales

Take $m\ge8$ rows of $r\ge2$ sites with one signal qubit per site. On a row write $g_\pm=(|0^r\rangle\pm|1^r\rangle)/\sqrt2$. Use the encoded state
$$
 \psi_0=(g_+^{\otimes m}+i g_-^{\otimes m})/\sqrt2 .
$$
This is the rectangular repetition code example of Riedel with a phase making both logical laws unbiased. The products of Pauli $X$ along rows are disjoint copies of the sign, and the products of Pauli $Z$ down columns are disjoint copies of a second observable. In fact each column product exchanges the two tensor powers. Each row product anticommutes with each column product by the single intersection, so even one such pair has no common eigenvector. Reading the sign requires access to at least one entire row. If a region misses a qubit in every row, the reduced states of the two sign alternatives agree, since tracing a qubit removes each cat's off-diagonal terms.

Attach independent maximally entangled pairs of dimension $D=10\cdot3^{mr}$ on separate registers along a spanning tree of each row, extending both measurements by the identity there. These registers leave the copy equalities, incompatibility and readout lower bound unchanged. They model strong internal bonds. A coloring that splits any row cuts at least one pair, contributing a factor $D^{-2}$ to the purity product, so the total weight of such colorings in counting measure is at most $3^{mr}/D^2\le 1/100$. The total weight is at least one. Conditional on intact rows, if $d$ colors occur the weight per coloring is one for $d=1$ and $2^{-d}$ otherwise. This follows because every nontrivial bipartition of the rows has two equal Schmidt weights. For $m=8$ the weights for $d=1,2,3$ total $3,\,762/4,\,5796/8$ respectively. The conditional chance for all colors therefore exceeds $3/4$, and only increases with $m$. Indeed by inclusion-exclusion the ratio of bad weight to good is
$$
 \frac{6(2^m+2)}{3^m-3\cdot2^m+3},
$$
whose numerator grows by less than twofold and denominator by more than twofold. Thus every row stays intact with probability at least $99/100$ and all cells contain a row with probability above $(99/100)(3/4)>2/3$. The row observable passes, whereas the column observable cannot pass. Both redundancies and the minimum sign readout size can grow without bound. Placing the sites of a row at arbitrary separations changes none of these tests. The criterion uses information in the state beyond the bare list of regions.

### Switching between nested scales

To see the role of the state for fixed regions, use the nesting in Eq. (9) of the same paper. Take $r\ge16$ sites in a single region $F$ and $m-1$ further single sites with $m\ge8$. Use
$$
 \frac{1}{\sqrt2}
 \left(g_+^F\otimes |+\rangle^{\otimes(m-1)}
       + i g_-^F\otimes |-\rangle^{\otimes(m-1)}\right),
 \qquad |\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2 .
$$
Observable $A$ uses the row product of $X$ on $F$ and $X$ at each outside site. Observable $B$ uses $Z$ separately at each site inside $F$. Each inside $Z$ exchanges the two cats, so these are copies of $B$. Both signs occur for both observables. The large copy of $A$ anticommutes with every copy of $B$. The region $F$ may itself be much smaller than the separation of the outside sites.

Give the sites of $F$ the same ancillary registers as for the row tree. First keep all these registers in a product state. The whole state is a sum of four product vectors, so every cut has Schmidt rank at most four. Thus each purity is at least $1/4$ by Cauchy–Schwarz and $w\ge1/64$. The probability under $\nu$ that some cell misses $F$ is at most
$$
 64\cdot3(2/3)^r<1/3.
$$
Every copy of $B$ stays intact, so $B$ passes. Now entangle the tree bonds within $F$ as before, changing neither the regions nor the projectors. The weight of splittings of $F$ is at most $3^{r+m-1}/D^2\le1/100$. Given an intact $F$, the same $m$-flag calculation as for whole rows applies. Hence $A$ passes. In each version the other observable necessarily fails. The two redundancies can be made arbitrarily high independently.

### Fixed microscopic dimensions

There is also a version in which even a long, contiguous block of **qubits** can be a necessary readout. This avoids relying on large internal registers to offset the many possible colorings of a block. In a finite system join two sites if their two-site reduced state is entangled, meaning that it is outside the trace-norm closed convex hull of product states. Draw one independent uniform color per connected component of this graph and retain the same purity weight and thresholds. This is the hypothesis that internally linked quantum systems should remain together when distributing access. No candidate record is used to build the graph. The compatibility proof uses only a common coloring law and so applies without change. This is an alternative test. The two passing families are not to be combined.

For the rectangular example use a path of dimension-two bonds in each row. A neighboring pair of sites is entangled because tracing to the bond leaves a maximally entangled pair. Distinct rows have separable two-site marginals since tracing out a third row kills the cross terms between sign components, and the bonds do not link rows. Thus the connected components are exactly the rows with at most three qubits per site. All rows are intact and the same conditional coverage calculation applies. In the nested example the singletons inside $F$ have separable pair marginals before bonding, since their joint row state is the equal mixture of the two cats, diagonal in the computational basis. An inside-outside or outside-outside pair is separable by tracing out another outside sign copy. Hence the nested switch persists with just path bonds of dimension two.

For an example using strictly one qubit per site take $m\ge8$ rows and write
$$
 |W_r\rangle=r^{-1/2}\sum_{j=1}^r|0\cdots 1_j\cdots 0\rangle,
 \qquad h_\pm=(|0^r\rangle\pm|W_r\rangle)/\sqrt2 .
$$
Replace $g_\pm$ by $h_\pm$ in the rectangular state, with no extra registers. Measuring the sign in each row gives copies, assigning the orthogonal complement of the two sign vectors to either label. Each within-row pair has marginal
$$
 (1-1/r)|00\rangle\langle00|+r^{-1}|u\rangle\langle u|,
 \qquad u=(|01\rangle+|10\rangle)/\sqrt2 .
$$
Partial transpose on the second site has the principal minor on $00,11$ of determinant $-1/(4r^2)$. This certifies entanglement since transposing one factor preserves positivity of product states and thus of their convex mixtures and limits. As before, between-row pairs are separable. Exactly the rows are colored together and the sign passes. Whenever a region omits a site from each row, both sign alternatives have the all-zero vector in their reduced supports. Indeed tracing over a missing excitation contributes a positive multiple of the zero-string projector in each row. Such a region cannot discriminate the signs perfectly. An exact copy would have to do so, since its projection on the input gives one sign component and the complementary projection gives the other. Hence each copy needs at least one full row, whose diameter can grow arbitrarily even in a contiguous chain of qubits.

This proves the individual-criterion assertion. No assertion that all rejected observables are individually incompatible with the selected family is needed or implied.

## A stronger maximality question

The test just proved resolves maximality subject to the individual criterion, the form requested in the motivating paper. The phrase “unique maximal family” also has stronger possible interpretations. There are three notions worth distinguishing.

* A unary test can make **all** the records passing it jointly compatible. The passing family is then the unique greatest compatible family of admissible records.
* One can ask for a uniquely selected family that is inclusion-maximal even against additions from **outside** the test. If objectivity requires covariance, the natural competitors are the families respecting the symmetries of the input.
* There need not be only one inclusion-maximal compatible family of unfiltered records. Furthermore a covariant rule cannot always select even one that is maximal against **arbitrary** additions.

Here is an independent test with an optimality theorem for the second notion, a proof of the obstruction in the third, and an exact description of what is possible if a reference frame is supplied. It uses its own state-dependent test and need not select the same records as the tripartition test. This strengthening concerns any **finite number of sites**, with no bound on that number or the dimensions of the site Hilbert spaces. It permits all nonempty subsets as regions and all recorded observables with at least two mutually disjoint nonempty copies, as in the question. Measurements have discrete orthogonal projectors summing strongly to the identity. Labels that annihilate the input are allowed. Compatibility always concerns every specified copy, including its action on refined components.

### A. Readability of a proposed decomposition

Normalize the state vector $\psi$. A list $B=(b_s)$ consists of nonzero orthogonal vectors summing to $\psi$, identified up to permutation. It is at most countable, since $\sum_s\|b_s\|^2=1$. Write $p_s=\|b_s\|^2$. For each unordered nontrivial cut $C=\{F,F^c\}$, make a graph on the list. Join $s,t$ if on **either** side $R$ the reduced operators
$$
 d_R(s)=\operatorname{Tr}_{R^c}|b_s\rangle\langle b_s|,\qquad d_R(t)
$$
have supports that are not orthogonal. The support here is the closed range span. The edge test is $\operatorname{Tr}(d_R(s)d_R(t))>0$ for some side. Indeed this trace is the squared Hilbert–Schmidt norm of $d_R(s)^{1/2}d_R(t)^{1/2}$, which vanishes exactly for orthogonal supports.

Call $B$ **readable** when each pair $s\ne t$ is in different connected components for at least one cut. The cut may depend on the pair. Equivalently, the tuple of graph components over all cuts identifies the index $s$. A one-vector list is always readable.

**Lemma.** Readability is equivalent to being the joint outcome decomposition of some family of recorded observables. An observable with two copies suffices for each cut used in the forward construction.

**Proof.** On each side of a cut, take the closed span of the reduced supports for each connected component. The spans for distinct components are orthogonal. Project onto these spans, assigning any unused orthogonal complement to one label. Each $b_s$ is fixed by the projector for its label and is killed by all the others. This follows since the norm squared outside a local subspace is the reduced trace against its complementary projection. On $\psi$, both sides therefore return the same sum over the component, giving exact copies. Cuts with only one component may be omitted. Readability makes all joint labels distinct.

Conversely, merge equal joint labels in a common decomposition. For a pair with distinct labels choose any observable distinguishing them and two of its disjoint copies. Cut along the region of the first. Each side contains a copy, so indices with different outcomes for this observable have orthogonal reduced supports on **both** sides. Every path keeps the outcome fixed. Thus this cut separates the pair. $\square$

For any readable list define the following unary test. Accept $A$ if for every $s$ there exists a label $a_s$ such that
$$
 P^R_{A,a_s} b_s=b_s \qquad\text{for every specified copy }R\text{ of }A .
$$
All other labels then kill $b_s$. Denote the family accepted by this test by $\mathcal F(B)$. Its common decomposition is exactly $B$ because the copied component projectors constructed in the lemma belong to it and distinguish all indices.

A useful uniqueness detail applies also to infinite families. For a fixed outcome tuple, project orthogonally onto the closed intersection of its designated outcome spaces. The corresponding component is this projection applied to $\psi$, because all other tuples differ in at least one label and are orthogonal to the intersection. Consequently any joint decomposition of a larger compatible family refines $B$ when the family contains $\mathcal F(B)$. Grouping by the old labels recovers precisely the old vectors. A group of vectors with zero sum contributes nothing by orthogonality.

### B. A compact optimization without a catalogue of records

Minimize
$$
 J(B)=\sum_s p_s^2.
$$
This is the probability that two independent realizations have the same joint outcome, or equivalently minimizing it maximizes the Rényi entropy of order two. It stays finite for a countable alphabet. Any strict split of a nonzero outcome lowers $J$, since
$$
 \left(\sum_i q_i\right)^2-\sum_i q_i^2
      = 2\sum_{i<j}q_i q_j
$$
for nonnegative summable weights, with strict positivity if at least two are positive. The countable formula follows by monotone limits of finite sums.

We prove attainment carefully. Sort lists by decreasing norm, allowing any order at ties, and append zeros to finite lists. Use the norm topology of $\ell^2(\mathbb N;\mathcal H)$, where $\mathcal H$ is the full tensor product. Zero entries are ignored by the graphs.

**Uniform localization of vectors.** For each site $i$,
$$
 \rho_i=\operatorname{Tr}_{i^c}|\psi\rangle\langle\psi|
     =\sum_s d_i(s).
$$
For any two different indices a separating cut has one side avoiding $i$. Their reduced supports on that side are orthogonal. A projection onto the first support fixes the first vector and kills the second. It commutes with every operator at $i$, so the cross term disappears upon reduction to $i$. Finite partial sums give the identity by trace norm continuity. Indeed rank-one differences have trace norm at most the norm difference of the vectors times the sum of their norms, and partial trace contracts trace norm on self-adjoint operators by duality.

Choose for each site a finite-rank projector $E_i$ with $\sum_i \operatorname{Tr}[(I-E_i)\rho_i]<\epsilon$, possible by the positive trace-class spectral decomposition. Then
$$
 \sum_s\|(I-\bigotimes_i E_i)b_s\|^2<\epsilon ,
$$
because the complement of the product projection is bounded by the sum of the individual complementary projections, as seen in their joint binary decomposition. This puts each coordinate in a common totally bounded set. All vectors lie in the product of the local supports of the $\rho_i$, a separable space even for nonseparable site spaces.

**Uniform control of the number of large components.** For one cut let $w_c$ be the total weight of graph component $c$. Group the vectors by component. On each side the different groups have orthogonal supports, so the reduced state on that side is block diagonal, with block traces $w_c$. In particular $(w_c)$ is obtained by grouping the positive eigenvalues of that reduced state, counted with multiplicity. Orthogonality on the opposite side eliminates the cross terms. For every $\delta>0$ a fixed finite number $m_C$ of those eigenvalues carries mass greater than $1-\delta$, independently of the split. The components containing the corresponding eigenvalues therefore carry that much mass with at most $m_C$ labels.

With $k>0$ cuts, choose $\delta=\epsilon/k$. Applying the union bound to the random index of law $p_s$, at least $1-\epsilon$ of the mass belongs to the chosen components simultaneously for all cuts. At most $\prod_C m_C$ indices qualify by readability. Since the list is sorted, this bounds its squared norm tail beyond a uniform finite position by $\epsilon$. With no cuts only the one-vector list is readable.

**Closure.** The two uniform bounds give total boundedness by first truncating the list, then covering finitely many vector coordinates by finite nets. In a norm limit, sorting and orthogonality persist. The vector sum is still $\psi$, since by orthogonality the norm of each vector tail is the square root of its weight. To check readability, take two surviving indices. In the approximants some one cut separates them along a subsequence since there are finitely many cuts. If connected in the limit on this cut, a finite path of strictly positive traces would persist along the subsequence by continuity, a contradiction. Thus the readable lists form a compact set. Also $J$ is continuous, since changes of the probability list in sum norm are bounded by twice the change of the vector list in Hilbert norm by Cauchy–Schwarz.

### C. Covariance and tie resolution

The input has no preferred basis within any tensor factor. Let $K$ consist of local unitaries and permutations of equal-dimensional sites, composed in any order, that preserve the ray of $\psi$. Correct the common phase so that each resulting map fixes $\psi$. These transformations act on lists and on records by conjugation and transport of regions. Using every permutation treats the given tensor factors without any additional spatial data.

In the optimization retain precisely the readable lists fixed **as unordered lists** by $K$. This constraint is closed. For each transformation, each surviving index in a limit has an image with the same positive weight. In approximants its image lies in a uniformly bounded initial segment by sorting and normalization. Passing to a subsequence identifies its image in the limit. Applying the same argument to the inverse gives equality of the unordered sets. The constraint is nonempty because the single vector $\psi$ is allowed. Compactness now gives a minimizer.

For completeness one can resolve even accidental ties by a fixed, basis-independent convention. This convention distinguishes inequivalent physical configurations using their complete tensor coordinates after minimization over frames. It is secondary to the collision probability.

1. Order the sites by their Hilbert dimensions, then the dimensions of the kernels of their local states, then their lists of positive local eigenvalues in decreasing order, using lexicographic order with zero padding. Allow every ordering within exact ties. Use ordered orthonormal eigenbases on each local support, with all choices inside degenerate eigenspaces. Each positive eigenvalue has finite multiplicity. Hence the space of choices is compact, a finite union of products of compact finite-dimensional unitary groups. In the countable case compactness also follows by a diagonal subsequence. Changes of such frames act continuously on tensor coordinates by approximation with finite linear combinations of elementary eigenvectors.
2. Allow all norm-sorted orders of the minimizing lists, as already included in the compact set above, and a common phase applied to both state and list. In every such representation form the real and imaginary parts of the coordinates of $\psi,b_1,b_2,\ldots$ in the product basis. Enumerate them in increasing sum of their nonnegative indices, resolving equal sums lexicographically, with index zero for $\psi$, and real part first. Coordinates outside a finite basis count as zero.
3. Minimize the first real coordinate, then the next over the previous minimizers, and continue. The nested nonempty closed sets in a compact space have nonempty intersection. All surviving representations have the identical coordinate string. Two such realizations are related by a site permutation and local basis changes, with the common phase correction. These changes extend to the full spaces since sites were matched with the same dimension and spectrum, including equal kernel dimension. They take $\psi$ to itself and therefore belong to $K$. Since each list is $K$-invariant, the two unordered lists agree.

The kernel dimension in step 1 matters when the positive spectrum is infinite. The construction on the supports does not make a choice of bases on the kernels. Extension only uses the existence of unitaries between equal-dimensional orthogonal complements.

The coordinate convention is part of the rule. It does not assert that nature prefers one tie convention. Under a change of local bases, relabeling of sites or change of phase of the input, the permitted representations of the transformed problem give the same coordinate strings. Thus the selected unordered list transports with the input. Denote it by $B_*$. The test in A using $B_*$ only inspects the input state, the tensor structure and the offered observable. The state calculation uses reduced supports, probabilities and symmetries of trial vectors. There is no scan of a given collection of competing recorded observables or dependence on what an observer chooses to submit. For finite-dimensional algebraic input this defines a decision procedure as well. At most $\dim\mathcal H$ slots are needed. The graph tests, sorting, equalities under unitary symmetries, and lexicographic minimizations are finite first-order conditions on reals after splitting complex coordinates. Real closed field quantifier elimination applies. Efficiency is not claimed.

### D. Optimality and its sharp limitation

**Theorem.** The test selects one $K$-invariant compatible family $\mathcal F(B_*)$. No strictly larger $K$-invariant compatible family exists containing it. If the symmetry restriction is dropped in the optimization and ties are settled in a supplied fixed frame, the resulting unary test selects one inclusion-maximal compatible family against arbitrary additions.

**Proof.** Invariance follows by transporting the eigenvector test. Suppose a strictly larger invariant compatible family exists. Its list of nonzero joint outcomes after merging equal labels is invariant, by the projection uniqueness argument in A. It is readable by the lemma there, and it refines $B_*$. If no old component is split, every added record already passes the test on the old list, contradicting strict enlargement. Otherwise $J$ is strictly smaller, contradicting optimality. This proves the first assertion.

For the second assertion, optimize over all readable lists. For ties use the coordinates of the lists in a fixed ordered product basis of the local supports, with an order on the sites. One can fix the phase of the state by making its first nonzero coordinate positive. Minimize over sorted lists in those coordinates without varying the frames. Compactness gives a unique sorted list by the same coordinate argument. Now the refinement proof applies to any compatible enlargement. The extra frame is used only for ties and is additional data. $\square$

**Why unrestricted maximality and input-only covariance cannot both be required.** Take two qubits in
$$
 \psi=(|00\rangle+|11\rangle)/\sqrt{2}.
$$
All $U\otimes\overline U$ fix this vector. Because every recorded observable uses at least two mutually disjoint nonempty copy regions, on two qubits every record must use one qubit on each side (the degenerate empty-region/full-system pair $(\varnothing,\Omega)$ is excluded). Both reduced states are faithful ($\rho_1=\rho_2=I/2$), so there are no hidden null subspaces: any outcome projector equal to $0$ or $I$ on one qubit must match the identical scalar projector ($0$ or $I$) on the other qubit, yielding only trivial $(I,0,\ldots)$ resolutions compatible with every decomposition. Every nontrivial measurement therefore contains a rank-one projector $P$ on the first qubit. In a covariant family its orbit includes a rank-one $Q$ neither equal nor orthogonal to $P$. Common components would imply $([P,Q]\otimes I)\psi=0$, which is impossible because the norm squared of that vector is $\operatorname{Tr}([P,Q]^\dagger[P,Q])/2>0$. Thus an invariant compatible family here has only trivial $(I,0,\ldots)$ records, so a copied computational-basis measurement could always be added if invariance were abandoned. The obstruction uses no restrictions on the complexity of the test.

There are also distinct unrestricted maximal families. For this state the copied computational basis and copied Hadamard basis each specify two rank-one joint branches. Any compatible extension must preserve those one-dimensional branches. Including every measurement diagonal on the respective branches gives two different maximal families. Thus uniqueness can describe a selection rule or a screened class, but cannot be a property of the entire unfiltered compatibility relation.
