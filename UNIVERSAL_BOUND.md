# Sharp uniform LOCC lower bound for all orthonormal LDOI bases

## Exact question and result

Johnston–Russo ask, after Corollary 15, whether every uniform ensemble of an orthonormal LDOI basis in Definition 6 admits LOCC success at least 1/2. They prove the lower bound 1/2 − (n−2)/(2n²), uniformly at least 7/16. The following written proof answers their uniform question affirmatively for every n ≥ 2 and establishes sharpness in each dimension.

For each {i,j}, let m_ij be the larger squared modulus of the two coefficients of either state in the orthonormal pair on span{|ij⟩,|ji⟩}. Orthogonality in two dimensions makes this value the same for both states. The protocol below attains
```
1/n + [2(n−2)/(n²(n−1))] ∑_{i<j} m_ij  ≥  1/2.
```
It works with arbitrary complex coefficients and an arbitrary orthonormal basis on the diagonal span. The inherited PPT upper bound 1/2 for the balanced Fourier example gives sharpness in every n ≥ 3. For n=2 use the Bell basis from Johnston–Russo Remark 13. [Primary paper, Definition 6, Corollary 15 and the following question, and Example 17](https://arxiv.org/html/2604.12808v2#S3)

## Proof

Use the pair-projection protocol already published for the balanced Fourier case by trureturing. Alice applies the instrument with Kraus operators P_S/√(n−1) over unordered coordinate pairs S. Bob tests membership in S. For an input in the pair block {i,j}, the event S={i,j} has probability 1/(n−1), independent of the amplitudes, and leaves the state unchanged. Every other nonzero branch yields Bob outside S.

On the matched branch, write the two input states α|ij⟩+β|ji⟩ and γ|ij⟩+δ|ji⟩. Alice measures in the equal-amplitude basis (|i⟩±|j⟩)/√2 and sends the sign. With Alice outcome sign s, Bob's two unnormalized states are (α|j⟩+sβ|i⟩)/√2 and (γ|j⟩+sδ|i⟩)/√2. Their inner product is (ᾱγ+β̄δ)/2=0 and their norms are both 1/√2. Bob measures the corresponding orthonormal basis, obtaining the label with certainty. This is the two-coordinate realization of the standard orthogonal-pure-state LOCC discrimination mechanism.

On the unmatched branch, the coordinate measurements identify one of |ij⟩ or |ji⟩. The probability of each oriented readout, conditional on having missed the correct pair, is its squared coefficient. For each unordered input pair, guess the state with the larger squared coefficient at the observed orientation. The two probability rows are interchanges of one another, hence this rule has conditional success m_ij on each of the two states, including ties with a fair choice. Branch probability is (n−2)/(n−1). At n=2 that branch is absent. Diagonal inputs receive no correct guesses. Averaging the pair contribution [1+(n−2)m_ij]/(n−1) over the n² equiprobable inputs gives the formula.

## Equality characterization

Let M_i be the largest squared modulus of a diagonal-basis coefficient on |ii⟩. Equality in the uniform 1/2 lower bound holds precisely when every pair is balanced and every M_i≤1/2.

For n≥3 the preceding formula is strictly greater than 1/2 as soon as one pair is unbalanced. For balanced pairs, suppose M_i>1/2 for some i. Modify Alice's initial instrument to use the singleton projector on i and the uniform pair instrument on the remaining n−1 indices. The latter has normalizer √(n−2). Decode diagonal input on the singleton branch if Bob reads index i, choosing its most likely diagonal label. All off-diagonal branches keep a fair sign guess except matched pairs, which are decoded perfectly. In success summed over the n² labels before division by n², the off-diagonal baseline is n(n−1)/2. The aggregate gain for matched pairs is (n−1)/2, since there are (n−1)(n−2)/2 remaining pairs and each pair contributes 1/(n−2). Singleton diagonal decoding contributes M_i. Thus the achieved value is 1/2+(M_i−1/2)/n²>1/2.

Conversely, when all pairs are balanced and every M_i≤1/2, the paper's PPT upper bound in Theorem 10 is 1/2. In its Eq. (28) take every dual parameter c_i=1/2, so both the inequalities c_i≥M_i and the product constraints hold. The LOCC lower bound therefore forces equality. In n=2 the product measurement in the computational basis attains (m_12+M_1)/2, with M_1=M_2 by unitarity; either strict imbalance makes this larger than 1/2. The same dual certificate covers the balanced case.

## Exact optima for all balanced-amplitude pair blocks

The remarks after Theorem 10 explicitly conjecture, on numerical evidence, tightness of the PPT bound (29) for balanced blocks. The protocol below attains it even by finite-round LOCC.

Assume every pair block is balanced. Write L for the set of coordinates with M_i≤1/2. If |L|≥2, make each coordinate outside L a singleton and use the uniform pair instrument on L. The total unscaled gain from the matched pairs is |L|/2. The diagonal guesses contribute ∑_{i∉L} M_i, while the unmatched baseline remains n(n−1)/2. Taking c_i=max(M_i,1/2) in Theorem 10’s PPT dual proves that the achieved value is optimal:
```
opt_LOCC = opt_PPT = [n(n−1)/2 + ∑_i max(M_i,1/2)] / n².
```
If L is empty the same result follows from the computational-basis protocol, already covered by the source. The result with every M_i≤1/2 is already in the public earlier proof. The mixed case with at least two small columns follows by the new singleton-and-pair construction here. If there is exactly one small column ℓ, set h to a minimum-M coordinate among the others, and write m=M_h>1/2 and c=max(M_ℓ,1/(4m)). Then the exact LOCC and PPT value is
```
[n(n−1)/2 + ∑_{i≠ℓ} M_i + c] / n².
```
The PPT dual sets c_ℓ=c and c_i=M_i otherwise. Every product involving ℓ is at least 1/4 because m is minimal, and products between the other coordinates are greater than 1/4. If c=M_ℓ, the computational-basis protocol attains this bound.

If c>M_ℓ, let t=1/(4m²)≤1. Alice's initial instrument has a two-coordinate Kraus operator |ℓ⟩⟨ℓ|+√t|h⟩⟨h|, a singleton Kraus √(1−t)|h⟩⟨h|, and full singleton projectors on the remaining coordinates. Its effects sum to I. Singleton branches use the coordinate readout, decoding a diagonal label if Bob finds the same coordinate and guessing a fair pair sign otherwise. In the two-coordinate branch Bob tests pair membership; he and Alice use coordinate readout and fair sign guessing for a miss. On a match both measure in equal-amplitude bases, using matched phases if the balanced states have complex coefficients. Fix their phases so the input states are (|ℓh⟩±|hℓ⟩)/√2. After Alice's filtered Kraus the states are (|ℓh⟩±√t|hℓ⟩)/√2. The equal/unequal parity measurement gives unnormalized correct probability (1+√t)^2/4 for each label. The total gain over the fair-guess baseline on the pair is √t. There are no other off-diagonal changes. The singleton diagonal score loses M_ℓ+t m compared to the full computational measurement. Thus the net unscaled gain is √t−t m−M_ℓ=1/(4m)−M_ℓ, attaining the dual bound. This supplies the remaining case.

## Priority and verification scope

The earlier trureturing proof solves Example 17, gives the same pair instrument and branch decomposition, and explicitly extends the 1/2 conclusion to *balanced-amplitude* off-diagonal blocks under a stated diagonal-basis condition. Its larger-scope lower-bound extension allows arbitrary diagonal basis for balanced blocks. The unbalanced extension above changes the matched branch to Bob's conditional basis and uses the larger-coefficient decision rule on unmatched branches. It resolves the separate uniform lower-bound question and determines the exact value for every diagonal basis with balanced off-diagonal blocks, including one small diagonal column by a weighted two-coordinate filter. Equality of the PPT and LOCC optima for arbitrary unbalanced ensembles remains open. This is a short extension combining the published protocol and the elementary two-state construction, and it should be credited accordingly. [Earlier protocol and scope](https://www.trureturing.org/research/johnston-russo-2026-fourier-ldoi-locc-tightness/) · [Orthogonal-state LOCC discrimination](https://arxiv.org/abs/quant-ph/0007098)

An internal reviewer independently found the unbalanced extension. Independent audits checked the weighted filter and reproduced its two-coordinate construction, conditional score, and PPT dual. See the exact rational qutrit replay in check_weighted_filter.py. Additional priority searches for the precise unbalanced and universal claim surfaced the original problem and the balanced predecessor. Priority remains provisional. The written argument is general. The exact computation for the balanced case is a separate reproduction. No human peer review, public release, or external correspondence has been made for this extension.
