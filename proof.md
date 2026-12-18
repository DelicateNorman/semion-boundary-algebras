# Semion swaps and the two-primary stacking relations

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions. Research note for review, 18 December 2026.

## 1. Results and the unresolved independence test

Use the two-dimensional Brauer group of Haah [1], with no Clifford or symmetry restriction on equivalences. Write $S,C$ for the classes of the **unbarred** semion and $U(1)_4$ invertible subalgebras of Chen, Sun, Tantivasadakarn, Wang and Yang [2], and $F$ for the three-fermion algebra of Kwan, Long and Haah [3, Fig. 1, top row]. We use Yang's half-plane invariant $I$ [4]. In its target, $[r]$ denotes a positive rational modulo rational squares; $[1]$ is trivial.

**Theorem.** For these specific, finite-dimensional lattice models,
$$
  4S=F,\qquad 2C=2S,\qquad I(S)=[2],\qquad I(C)=[1].
$$
In particular both swaps admit uniform half-plane truncations. With the nontriviality theorem of [3] and eightfold cancellation from [2], we obtain
$$
         \langle S,C\rangle\simeq\mathbb Z/8\oplus\mathbb Z/2,
         \qquad S\mapsto(1,0),\quad C\mapsto(1,1).
$$
These are statements about the full operator algebras. Condensing an isotropic subgroup just on the level of anyon data, as in [2, (336)], does not itself prove the second relation. Nor do we assume a general dictionary between boundary theories and stable circuit classes.

**What remains.** Adjoin all the odd-prime factors $B_{p,k}$ of [4, Def. 6.2]. For a nonsquare $\nu_p$ define $E_p=[B_{p,1}]+[B_{p,-\nu_p}]$ (here brackets denote Brauer classes). We reduce faithfulness of the resulting pointed Witt group map to a single question:
$$
       \text{Can }\quad \epsilon F+\sum_{p\in P} E_p=0
       \quad\text{for a finite nonempty set of odd primes }P,\ \epsilon\in\{0,1\}?
$$
We do not decide it. The results use the cited preprints as specified, not independent proofs of their structural and nontriviality theorems.

\newpage

## 2. Locality, inputs and proof strategy

The ambient algebra is the union of finite tensor products of on-site matrix algebras, with the obvious unital inclusions. A map has bounded spread if the support of every image lies within a fixed distance of the original support. An invertible subalgebra $B$ and its commutant generate the whole algebra locally: multiplication identifies their algebraic tensor product with it and each local operator admits a finite sum of separated products within a fixed enlargement of its support. Stable equivalence allows tensoring either side with a full spin algebra (finite site dimensions) and requires a unital $*$-isomorphism of bounded spread with bounded-spread inverse. Tensor product is addition and the commutant represents the inverse [1, §2; 4, §3].

The Brauer swap on two copies of the ambient system exchanges the two $B$ factors, fixing the commutants. A half-plane truncation is a locality-preserving automorphism equal to that swap sufficiently far above the cut and the identity sufficiently far below. The square acts only on a strip. With uniform bounds on spread and transition width for all horizontal cuts, [4, §§2, 4] gives a stable invariant: the square class of the one-dimensional GNVW index of that square. We use its additivity and invariance under stable equivalence, and orient the index so a right qubit shift has index two.

**Inputs.** The microscopic presentations, local generation, opposite-chirality factorizations and order-eight upper bound are from [2, Theorem 1, Proposition 2, Appendices A and G]. For $F$ we use the explicit generators and Theorem 1.1 of [3]. Its nontriviality is a separate result; it would not follow from the half-plane calculation. For the odd primes we use [4, Theorem 6.11]. The GNVW properties used below are as in [4, Theorem 2.2; 5].

**Route.** Sections 3–6 split three semions into a reversed semion and the specific three-fermion algebra. Sections 7–10 compute the semion index without assuming a general rule for counting anyons. Sections 11–14 extract ordinary qubits from a pair of four-state factors, compute the remaining algebra, and treat the swap on **all** sectors. Sections 15–16 assemble the result. All radii are independent of the number of cells. No infinite product of noncommuting gates in a prescribed sequential order is needed.

\newpage

## 3. Edge conventions and presentations

Label outgoing horizontal and vertical edges of $r\in\mathbb Z^2$ by $h_r,v_r$. Label faces by their lower-left vertices. Their incidence sets at an edge are
$$
     P(h_r)=\{r,r-\hat y\},\qquad P(v_r)=\{r,r-\hat x\}.
$$
Use $x,y$ for positive lattice translations and $\dagger$ on Laurent matrices for transpose with inversion of translations. With $e,f$ actual edges, $K_{fe}$ means the coefficient at $f$ in the translated column belonging to $e$. Put
$$
 M=\begin{pmatrix}y-1&x^{-1}y\\1-x-y^{-1}&x^{-1}-1\end{pmatrix},\quad
 K=M-M^\dagger
 =\begin{pmatrix}y-y^{-1}&(1+x^{-1})y+x^{-1}-1\\
 1-x-(1+x)y^{-1}&x^{-1}-x\end{pmatrix}.
$$
Write $W_r(a)=a_{h_{r-\hat x}}a_{h_r}^{-1}a_{v_{r-\hat y}}a_{v_r}^{-1}$, in that order.

Take $n=2$ for $S$, $n=4$ for $C$ and $\lambda=\exp(\pi i/n)$. We use the **order $2n$** unbarred hops $a_e$ of [2], not their Hermitian retractions. Their rules are
$$
 a_e a_f=\lambda^{K_{fe}}a_f a_e,\quad
 g_r=\lambda^{-1} W_r(a),\qquad
 g_r^n=1,\qquad a_e^n=\prod_{r\in P(e)}g_r^{n/2}.
$$
All generators are unitary. Loops commute, and $g_r a_e g_r^{-1}=\lambda^{2c_{er}}a_e$ where the column $c=(1-y,x-1)^t$ is translated to $r$. In particular at $n=2$ the sign is minus precisely at incident faces. Inverting each hop in the ordered star gives $W_r(a^{-1})=\lambda g_r^{-1}$ by reordering (the signed pair sum in the displayed order is $2$).

These rules follow from [2, (11), (44)–(45), (121), (297)–(300), (327)–(328)]. In the parent clock algebra $ZX=\lambda XZ$, the unbarred hop is $X_e Z^{Me}$ times $\exp(\pi i(n-1)/(2n))$. The latter phase matters for the power relation. The barred semion has the conjugate commutation and ordered-star phases.

\newpage

## 4. Completeness and uniform local generation

We explain why testing a finite set of relations suffices on the infinite plane. A word reduces, up to phase, to edge exponents $u$ of finite support. Its syndrome (commutation with loops) is $c^\dagger u$ modulo $n$. A zero syndrome makes $u$ modulo $n$ a finite cycle on the dual square lattice. It is a finite sum of dual plaquette boundaries, also over $\mathbb Z/4$: put the cycle in a finite rectangular disk and use vanishing first homology over those coefficients. Thus
$$
          u=d v+n w,\qquad d=(x^{-1}-1,y^{-1}-1)^t
$$
with finite integral patterns. Ordered stars and the power relations reduce this word to a loop product times a scalar. A loop product commuting with every hop has constant exponents modulo $n$ on adjacent faces, thus zero by finite support. Consequently a central word is scalar by the relations alone. This argument also works with conjugated phases.

Distinct words modulo scalar therefore have different characters for conjugation by the hops. In any nonzero representation by unitaries they are linearly independent: for a finite list, finitely many conjugations distinguish them, and these conjugations act diagonally on their span. Project onto each character by averaging powers with its inverse character. This also shows simplicity of the algebraic presentation: a nonzero ideal contains a scalar multiple of a unitary word. The same reasoning applies to finite tensor products with generators commuting between factors.

**Support caveat.** A long word might simplify to an operator with much smaller support. To infer bounded spread from generator formulas we use *uniform local generation*: an operator supported on $Y$ in the factor is a linear combination of words in generators based in a fixed neighbourhood of $Y$. For [2] the full-algebra reconstruction has this property before projecting to the factor: see the local factorizations (58), (64), (71), (324)–(326) and Appendix A. The lifts use local circuits and coefficientwise division of an integer pattern after fixed Laurent matrices. Apply a linear functional taking the unit to one on the complementary factor to obtain the assertion for the factor itself. Thus cycle filling is used for completeness, never to assert a bounded reconstruction radius.

For a Pauli family with invertible translation commutator matrix, local generation follows directly: each finite word's exponents are recovered from its commutators by the inverse Laurent matrix, and a supported operator expands in supported Pauli monomials. This applies below also to nonuniform supports.

\newpage

## 5. Three semions split off a reversed semion

In three identical semion factors label hops and loops by superscripts $1,2,3$. Take
$$
 m_e=a_e^1 a_e^2 a_e^3,\quad
 A_e=a_e^1(a_e^2)^{-1},\qquad B_e=a_e^2(a_e^3)^{-1},\qquad
 d_r=g_r^1g_r^2,\quad b_r=g_r^2g_r^3 .
$$
The $m$ family has the reversed phases of §3 since $i^3=-i$, with loops $g_r^1g_r^2g_r^3$. It commutes with both differences and both loop pairs. For involutions write $s(d)=i^{(1-d)/2}$ and $z(d,b)=(-1)^{(1-d)(1-b)/4}$ for commuting inputs. For $P(e)=\{p,q\}$ define
$$
 U_e=d_{\ell(e)}s(d_p)s(d_q) A_e,\qquad
 V_e=z(d_p,b_p)z(d_q,b_q) B_e,\qquad
 \ell(h_r)=r,\quad\ell(v_r)=r-\hat x .
$$
Here $A_e$ flips the two incident $b$ signs but preserves $d$, and $B_e$ flips $d$ but preserves $b$. Thus $U,V$ are involutions: $A_e^2=d_p d_q$, $B_e^2=b_p b_q$, and $z(-d,b)=b\,z(d,b)$.

**Commutation.** Within each family the sign for distinct edges is minus just when they share a face. The raw sign is $(-1)^{K_{fe}}$; the two $z$ changes in the $V,V$ case cancel. For $U_e,V_f$ the phase is
$$
       i^{-K_{fe}-|P(e)\cap P(f)|}\,
                 (-1)^{1_{\ell(e)\in P(f)}}.
$$
Indeed the raw difference vectors have dot product $-1$; each shared endpoint contributes $d/(i d)=-i$ since $s(-d)/s(d)=i d$. This includes $e=f$.

**Loops.** In the prescribed order one has
$$
             W_r(U)=-d_r,\qquad W_r(V)=-b_{r-\hat x-\hat y}.
$$
For the raw differences the star gives $-d_r,-b_r$. The rephasings change these as detailed on the next page.

\newpage

## 6. Identifying the three-fermion algebra

Let $R=\{r,r-\hat x,r-\hat y,r-\hat x-\hat y\}$. Since the dressed hops are involutions, multiply the four positive powers. Relative to the signed star of a raw difference, this adds the loop factors at $r-\hat x,r-\hat y$ of its species. For $U$ the $s$ factors give $\prod_{j\in R}d_j$ and the $\ell$ factors give $d_r d_{r-\hat x-\hat y}$. For $V$ each face in $R$ contributes two $z$ factors separated by a flip of $d$, giving $\prod_{j\in R} b_j$. This proves the two loop formulas, including their phases.

Use binary Laurent commutation matrices, row = translated generator and column = generator at the origin. In the order $U_h,U_v,V_h,V_v$ the matrix from §5 has diagonal blocks
$$
 D=\begin{pmatrix}Y&(1+x^{-1})(1+y)\\(1+x)(1+y^{-1})&X\end{pmatrix},
\quad X=x+x^{-1},\quad Y=y+y^{-1},
$$
and lower-left block $\left(\begin{smallmatrix}0&y\\ x&0\end{smallmatrix}\right)$, upper-right its adjoint. Use instead the four generators
$$
             x V_v,\quad U_h,\quad y^{-1} U_v,\quad V_h
$$
where monomials mean translations. With $L=(1+x^{-1})(1+y^{-1})$, this gives
$$
  \Omega=\begin{pmatrix}
   X&1&0&L\\1&Y&L&0\\0&\bar L&X&1\\\bar L&0&1&Y
  \end{pmatrix}.
$$
This is exactly [3, Fig. 1, upper row] in its unshifted panel coordinates (see the reproducible comparison with the figure source). Its determinant is $(1+XY+L\bar L)^2=1$. Hence by the character argument of §4 both families present the same algebra, without extra relations.

The loop formulas remove every dressing locally. From $m,A,B$ the original edge triple is recovered since the integer species matrix has determinant $3$, a unit modulo four. The commuting factors give an injective tensor product map by the same word argument. Both directions have bounded spread by §4. Thus $3S=-S+F$, proving $4S=F$. By [3, Theorem 1.1] and [2, Proposition 2 and the boundary correspondence of 4, §3], $4S\ne0$ and $8S=0$.

\newpage

## 7. A half-plane truncation for one semion swap

Use **two new copies** of the unbarred semion, indexed by $\sigma=+1,-1$, with their two barred commutants fixed throughout. At horizontal position $j$ write
$$
 L_j^\sigma=a^\sigma_{h_{(j,0)}},\quad
 U_j^\sigma=a^\sigma_{h_{(j,1)}},\quad
 V_j^\sigma=a^\sigma_{v_{(j,0)}},\quad
 g_j^\sigma=g^\sigma_{(j,0)}.
$$
These symbols are independent of §5. Set
$$
 d_j=g_j^+ g_j^-,\quad
 F_j=V_j^+(V_j^-)^{-1}s(d_{j-1})s(d_j)^{-1},\qquad
 e_j^\sigma=(1-\sigma d_j)/2 .
$$
Here $s$ is as in §5. The $F_j$ are Hermitian involutions commuting with all $d_k$; adjacent $F$'s anticommute and all more distant ones commute. This follows directly from §3, since the square of the raw difference is $d_{j-1}d_j$. Powers with a projection $e$ as exponent mean $1-e+We$ for $W^e$, always with $[W,e]=0$.

Set $\zeta=\exp(\pi i/4)$. Use the identity on edges based below row zero and the swap above row zero, with the following formulas taking precedence:
$$
\begin{aligned}
 t(L_j^\sigma)&=(iF_{j+1})^{e_j^\sigma} L_j^\sigma,\\
 t(U_j^\sigma)&=\zeta^{-\sigma} F_{j+1}^{e_j^\sigma} U_j^{-\sigma},\\
 t(V_j^\sigma)&=(iF_j)^{e_{j-1}^\sigma}(iF_{j+1})^{e_j^\sigma} V_j^\sigma .
\end{aligned}
$$
On loops use the same lower identity and upper swap, with
$$
                 t(g_j^\sigma)=i F_{j+1}g_j^\sigma.
$$
In particular $t(d_j)=d_j$. We check these formulas as exact operator identities. The order in the third line and the phase in the second line are essential.

\newpage

## 8. Finite verification of the seam relations

Here is a reproducible finite proof by sign cases. Normal order a transformed word as a left coefficient (functions of $d$ followed by increasing $F$ indices) times the **bare** word, i.e. the same word after exchanging upper copy indices, including $U$ but not $L,V$. For a bare letter $X$ the following table lists the signs in $X F_k X^{-1}=c_k F_k$, with all unlisted signs $+1$. The middle column lists the $d$ indices flipped by $X$.

| $X$ | flip | $c_{j-1}$ | $c_j$ | $c_{j+1}$ |
|:---|:---|:---|:---|:---|
| $L_j^\sigma$ | $j$ | $1$ | $\sigma d_j$ | $\sigma d_j$ |
| $U_j^\sigma$ | $j$ | $1$ | $-\sigma d_j$ | $\sigma d_j$ |
| $V_j^\sigma$ | $j-1,j$ | $\sigma d_{j-1}$ | $d_{j-1}d_j$ | $\sigma d_j$ |

This follows from $K$ and $s(-d)/s(d)=id$. For example $U_j^\sigma$ contributes $-i\sigma$ to conjugating either raw difference at $j,j+1$, and the two phase ratios are $-i d_j,i d_j$. Other edge letters have trivial action on this coefficient algebra. For an inverse use the same signs evaluated on the flipped values.

For clarity, the following are the full finite checks, with an executable version supplied. Write $P(w)$ for the left coefficient of $t(w)$ relative to the bare word. Start at $1$, and for each letter multiply on the right by its coefficient from §7 conjugated by the preceding bare prefix. For $X^{-1}$ use the adjoint of the letter coefficient conjugated by the inverse bare letter. Conjugations of a product apply from right to left. At fixed left signs $d$, all operations reduce to addition of phase exponents modulo eight and symmetric difference of finite sets:
$$
 (\zeta^a F_A)(\zeta^b F_B)=
 \zeta^{a+b+4|\{j\in B:j+1\in A\}|}F_{A\triangle B},
 \qquad F_A=\prod_{j\in A}^{\nearrow} F_j .
$$
This last identity counts precisely the inverted adjacent pairs.

\newpage

## 9. Check outputs and the squared action

For each word test both signs of each involved copy label (independently for pairs) and all $2^m$ assignments at the union of the flip indices, $m\le4$. With $j=0$ by translation, the rule of §8 gives:

- $P(X^2)$ for $L_j^\sigma,U_j^\sigma,V_j^\sigma$, respectively, is $i F_{j+1},\ i d_j F_{j+1},\ -F_j F_{j+1}$. These are exactly the corrections to the corresponding bare square required by the loop images.
- $P(W_{(j,0)})=i F_{j+1}$. For $W_{(j,1)}$ the coefficient is $s(d_{j-1})^\sigma s(d_j)^{-\sigma} F_j$. This converts the one unswapped $V_j^\sigma$ into $V_j^{-\sigma}$: its ratio commutes with the preceding pair of upper horizontal hops. All other stars are wholly on one side.
- For $X,Y$ in the three rows of the table centred at $0,k$ with $-3\le k\le3$, the sets in $P(XY),P(YX)$ coincide. Their phase difference in eighth-root units is $-2\sigma\tau$ for $(U_0^\sigma,L_0^\tau)$ and $(U_0^\sigma,V_k^\tau)$ with $k=0,1$ in the latter case, the opposite for reversed pairs, zero otherwise. This is the original commutation exponent minus the bare one. Farther apart there are no interactions. Off-table letters act trivially on coefficients and have unchanged commutators with bare images.

This verifies the hop presentation: the loop involutions are preserved since $F_{j+1}$ anticommutes with $g_j^\sigma$. Furthermore, substituting the two $V$ formulas gives $t(F_j)=F_{j+1}$ (the sector test uses just $d_{j-1},d_j$). The assignments define a bounded-spread endomorphism by §4.

For a simultaneous sign eigenoperator $X$ of all $\operatorname{Ad}F_j$ write $A(X)$ for its finite set of minus signs. We claim
$$
               t^2(X)=\left(\prod_{j\in A(X)}^{\nearrow}F_{j+1}\right)X .
$$
The next section proves this on the full algebra and computes the index. A second check in the parent clock algebra is supplied independently of the sign table.

\newpage

## 10. A sign-sector automorphism and its full index

The right side of the claim defines a map $\alpha$ by linearity: the commuting adjoint involutions split each local operator into finitely many sign components by the projectors $(1\pm\operatorname{Ad}F_j)/2$. Only nearby indices act. Moving $X$ across the prefactor for $Y$ gives exactly the reordering sign of the two prefactors, so $\alpha(XY)=\alpha(X)\alpha(Y)$. For the adjoint, reversing the prefactor and moving it past $X^*$ again give the same sign. The output sign set is $A(X)+2$, since $F_{j+1}$ toggles signs at $j,j+2$. Thus for sign set $A$ the inverse left-multiplies by the adjoint of the increasing product at indices $A-1$. Both maps are local.

For a seam letter split on the **left** $d$ signs. These sectors have exactly the $F$ signs given by §8. Substitution in $t^2$ gives the following left multipliers, with $a=e_{j-1}^\sigma,\ b=e_j^\sigma$ treated as bits:
$$
 L:\ F_{j+1}^b F_{j+2}^b;
 \qquad U:\ F_{j+1}^{1-b} F_{j+2}^b;
 \qquad V:\ F_j^a F_{j+1}^{a\oplus b}F_{j+2}^b .
$$
For $L$ this uses $(iF_{j+2})(iF_{j+1})=F_{j+1}F_{j+2}$. They agree with $\alpha$; other hops and both commutants are fixed by both squares. Thus $t^2=\alpha$, so $t$ is a QCA. Its translates supply uniform cuts.

**Index.** In a fixed wide strip let the column size be $D$ and each $F_j$ lie within $w$ columns of $j$. For $\alpha^m$ use [4, (1)] at cut zero with block length $K$ arbitrarily large compared with $m+w$. The right support algebra of the image of $[-K,K)$ has vector dimension between
$$
               D^{2K-O(1)}2^{2m-O(1)}\quad\text{and}\quad
               D^{2K+O(1)}2^{2m+O(1)}.
$$

\newpage

## 10a. Dimension bounds at the outer edge of a block

Here and only here the constants in $O(1)$ can depend on the fixed strip and $w$ but **not** on $m$ or $K$. Take $w\ge1$.

For the upper bound, sign projections of an input supported on $[-K,K)$ extend the support by at most $2w$. Successive applications multiply by $F$'s of indices at most $K+w+2m$. Any $F$ of index $\le K+3w$ has its right part in $[0,K+4w+1)$. All higher ones are fully on the right. Thus the support algebra lies in the algebra generated by the full matrix block $[0,K+4w+1)$ together with those higher $F$'s. To bound the dimension of this **generated algebra**, move every index $>K+5w$ to the end. Such factors commute with the matrix block and commute up to sign with the other $F$'s. All remaining factors fit into $[0,K+6w+1)$. The ordered suffix has at most $2^{2m+O(1)}$ possibilities. These intervals are inside $[0,2K)$ for large enough $K$.

For the lower bound, the image contains the entire block $[0,K-2w-2)$: inverse iterates use just one sign projection followed by factors of successively **lower** index, and the preimage fits in $[-K,K)$. Also $\alpha(F_j)=F_{j+2}$, so the image contains $F_j$ for $K+w\le j<K+2m-w$. Their preimages fit in the input block. These operators are supported wholly to the right of and disjoint from the smaller full block. Their ordered monomials are linearly independent. Indeed a nonempty finite product anticommutes with the generator just before its smallest index; applying this to symmetric differences distinguishes all sign characters. This gives the lower bound, since the right support algebra contains any wholly right-supported image.

The matrix size is the square root of this dimension, so
$$
          \operatorname{ind}(\alpha)^m
           =\operatorname{ind}(\alpha^m)=2^{m+O(1)}.
$$
Taking $m$th roots proves $\operatorname{ind}(t^2)=2$, hence $I(S)=[2]$. No index was assigned to an isolated non-tensor-product subchain.

\newpage

## 11. Pairing the four-state factors

Now use two copies $a_e,b_e$ at $n=4$, with loops $g_r,h_r$ respectively (here $h_r$ as a loop is distinguished from a horizontal edge by context). Set
$$
 u_e=a_e b_e,\quad v_e=a_e b_e^{-1},\qquad
 G_r=g_r h_r,\quad H_r=g_r h_r^{-1}.
$$
The two families commute across species. Within each the hop phase is $i^{K_{fe}}$, the ordered star equals $iG_r$ or $iH_r$, and the loop-hop law is that of a semion. We still have to handle powers: the loops need not yet be involutions. Define
$$
       Z_e=u_e^2\prod_{r\in P(e)}G_r
           =v_e^2\prod_{r\in P(e)}H_r .
$$
Equality follows from $b_e^4=\prod h_r^2$. The involutions $Z_e$ commute with both families, and hence with each other. For details let
$$
 p=(1+y^{-1},1+x^{-1}),\qquad L=2I+dp,\qquad
 J=\begin{pmatrix}0&x^{-1}\\-y^{-1}&0\end{pmatrix}.
$$
The exponent of $Z_e$ in each original copy is $Le$ up to a scalar in the word. Multiplication gives $KL=4J$ over the integers, so $Z_e$ anticommutes with exactly one hop in each original family and commutes with the others. The mate of $h_r$ is $v_{r-\hat y}$, that of $v_r$ is $h_{r-\hat x}$. This bijection also certifies independence of the signs. Squaring the formula for $Z_e$ gives one by §3.

Finally the **signed** star at $r$ of the $Z$'s equals $G_{r-\hat x-\hat y}^2=H_{r-\hat x-\hat y}^2$. Indeed the signed star of $u^2$ is $G_r^2$ (the ordering sign cancels the square of $i$), and $pd=2x^{-1}y^{-1}-2$. These are analogues of the unretracted condensate identities of [2, (14), (27), (124)], now inside two unrestricted four-state factors.

\newpage

## 12. Extracting an ordinary qubit at every edge

Order the edges lexicographically and let $r_j$ be the first-copy hop at the mate of edge $j$. Write $Z_j=(-1)^{z_j}$. A formula on input signs $z$ means a sum with the corresponding joint projections on the **right**, involving only the finitely many signs used in that formula. Put $\eta_{ij}=r_i r_j r_i^{-1}r_j^{-1}$, a scalar. Define
$$
       X_j\big|_z=\left(\prod_{i<j}\eta_{ij}^{z_i(1-2z_j)}\right)
                       r_j^{1-2z_j}\big|_z .
$$
The product is local since only nearby commutators contribute. These operators implement ordinary commuting bit flips. Indeed for any finite region of flips take a finite ordered set containing them and all their interacting neighbours. Write $R(z)=\prod_i^\nearrow r_i^{z_i}$ on this set. The formula is exactly $R(z\oplus 1_j)R(z)^*$ on input $z$, by cancellation of the common suffix. It toggles just $z_j$. Products along any two paths with the same endpoints telescope to the same expression; each flip is unitary and self-inverse.

Let $Q$ be the tensor-product qubit algebra generated by $X_j,Z_j$ and $D$ its relative commutant inside the two four-state factors. This gives an exact split $Q\otimes D$. Indeed each local operator commutes with all but finitely many qubit algebras. Split off that finite set by ordinary matrix units; the coefficients commute also with all the other qubits since the units do. This proves surjectivity with a uniform locality bound; finite matrix units give injectivity.

Inside the commutant of the $Z$'s this is the split into diagonal qubit operators and $D$. Evaluation at all $z=0$ therefore gives a unital homomorphism $\pi$ onto $D$, supported in a fixed enlargement, and is the identity on $D$. It can be calculated with only the finitely many qubits near the given support. In particular, evaluation is being used **after** exhibiting an exact tensor factor, not in place of proving one.

\newpage

## 13. What the evaluation retains

The commutant of the $Z$'s is generated by $u,v$. To see this, expand in local words in $a,b$ and project to simultaneous commutation by averaging the adjoint actions of the finitely many relevant $Z$'s. Each retained word has the two exponents at each edge of equal parity by the mate test. For powers $a^k b^\ell$ of equal parity use $u^{(k+\ell)/2}v^{(k-\ell)/2}$. Reordering costs only scalar phases. This is uniformly local on generator words.

Thus $D$ is generated by $\pi(u),\pi(v)$. Their two loop families have square one, by the signed star of §11 evaluated at $Z_e=1$. Their hops now have precisely the required squares since
$$
       \pi(u_e)^2=\prod_{r\in P(e)}\pi(G_r),\qquad
       \pi(v_e)^2=\prod_{r\in P(e)}\pi(H_r).
$$
The remaining semion relations, including the ordered phases, have already been proved. The presentation and simplicity argument of §4 give a faithful copy of the tensor product of two semion factors. Locality follows forwards from the displayed construction and backwards by the word projection just given and §4. In particular
$$
                 C+C=S+S
$$
in the Brauer group. This proves the microscopic lift of the particular condensation in [2, (336)].

**The swap at zero signs.** The Brauer swap $\tau$ on the two $C$ factors exchanges $a,b$ and fixes the two complementary factors. It fixes all $Z_e$ and therefore induces an automorphism on the evaluation quotient, acting trivially on the complements and sending
$$
                \pi(u_e)\longmapsto\pi(u_e),\qquad
                \pi(v_e)\longmapsto\pi(v_e)^{-1}.
$$
Both loop families are fixed there. This follows either by the symmetry of the expressions or from §3 applied to the inverse hops. For the quotient argument, the evaluation kernel in the diagonal algebra with coefficients in the other factors is the ideal generated by the $1-Z_e$: any one element uses finitely many signs.

It remains to justify an index calculation using this simpler involution. Merely restricting the state of every auxiliary qubit to zero would not justify that step.

\newpage

## 14. Removing the action on the qubits without changing the index

For a current involution $\theta$ fixing all $Z$'s set $Y_j=\theta(X_j)$, $P_j^\pm=(1\pm Z_j)/2$ and
$$
               V_j=P_j^+ + P_j^- X_jY_j .
$$
The product $X_jY_j$ commutes with all $Z$'s, hence $V_j$ is unitary. We have $V_jY_j=X_jV_j$ and $\theta(V_j)=V_j^*$. Therefore $\operatorname{Ad}(V_j)\theta$ is an involution fixing $X_j$ and all $Z$'s. It preserves earlier fixed flips, by commutation with $X_j,Y_j$, and induces the same zero-sign action.

**Finite layers.** Call two distinct edges neighbours if their mate hops have nontrivial scalar commutator. For an unprocessed edge $j$, on input signs, $Y_j$ has the form
$$
       \left(\prod_{k\sim j} f_{jk}(z_j,z_k)\right)
                  (r'_j)^{1-2z_j},
$$
where $r'_j$ is the second-copy mate and $f_{jk}$ are scalar phases. This holds initially by §12. Consequently $V_i$ is identity at $z_i=0$, and at $z_i=1$ it is $r_i(r'_i)^{-1}$ times a product of **one-variable** phases in individual neighbouring bits. For $i\ne j$, conjugating $Y_j$ by $V_i$ only multiplies it by another phase depending on $z_i,z_j$ if they are neighbours, and does nothing otherwise: the hop powers in $V_i$ do not depend on $z_j$, their commutations are scalar and only the factor involving $z_j$ can change. This proves the induction with a fixed range.

Choose a finite coloring with separations exceeding twice the fixed bounds on all these supports, including those of $X,Y$. Process one color at a time. The corresponding disjoint $V_i$'s form a layer satisfying the same cocycle identity $\theta(V)=V^*$ gate by gate. This yields a final involution fixing the whole qubit algebra, acting on its relative commutant exactly by the quotient action of §13, and fixing the original complementary factors.

\newpage

## 14a. Restoring the layers above a cut

The final involution has an explicit implementation. On the second residual semion use the locally finite commuting gates
$$
       s(\pi(H_r))^{(-1)^{r_1+r_2}} \qquad(r\in\mathbb Z^2).
$$
On a hop of that semion the gate ratios at its two incident faces have opposite factors $i,-i$, leaving the product of the two loops. This multiplies the hop by its square, hence sends it to its inverse. All other factors are fixed. Gates are local in the original algebra by §12. Keep just the gates based at or above the cut to get a uniform truncation. Its square is conjugation by the corresponding product of loops. This square acts as the identity far from the cut but we must still show it has index one.

Each loop is a signed ordered star of one species of residual hops. In a finite rectangle the product of the loops is therefore, up to a scalar, a product of boundary hops with exponents $\pm1$: all internal pairs cancel upon reordering by scalar commutators. For the half-plane take rectangles exhausting it with the other three edges receding. On any fixed local input the limiting conjugation is that of the product along the one remaining boundary, since remote hops commute with the input and pass other hops up to scalars. Those boundary conjugations commute and are local in a fixed strip. They constitute a finite-depth circuit by coloring, so the square has index one.

**Reversing a correction.** Suppose $\theta'=\operatorname{Ad}(V)\theta$ for a correction layer of §14. Each gate $V_i$ obeys $\theta'(V_i)=V_i^*$. Given a truncation $t'$ of $\theta'$, keep only correction gates so far above the cut that $t'(V_i)=V_i^*$ for each one kept. Write $V_+$ for this layer. Then
$$
            t=\operatorname{Ad}(V_+^*)t'
            \quad\text{truncates }\theta,\qquad t^2=(t')^2 .
$$
Indeed the extra gates cancel individually against their images, and adding a fixed buffer ensures the correct two bulk actions. All equalities of layers denote locally finite adjoint actions. Reversing the finite list preserves uniform bounds and the square. This proves $I(C)=[1]$.

\newpage

## 15. Order, independence and the odd-prime map

Put $D_2=C-S$. We have proved $2D_2=0$ and $I(D_2)=[2]$. The cyclic group generated by $S$ has order eight and its only element of order two is $4S$, with trivial invariant. Thus $D_2$ is nonzero and independent of $S$. Also $2C=2S$ has order four, so $C$ itself has order eight. This proves the asserted two-primary result. It concerns the specific algebras [2]; one cannot transfer it to an arbitrary representative with the same spins without an additional argument.

Here is the comparison including odd primes. Use the pointed Witt presentation of [2, (333)–(336)] for finite nondegenerate quadratic groups, with quadratic Gauss phases as in that paper. Its two-primary generators here are represented by the semion and the four-state theory, with difference of order two. For an odd prime $p$ send a one-dimensional form $\langle k\rangle$ over $\mathbb F_p$ (spin $e^{2\pi i k a^2/p}$) to $[B_{p,k}]$ of [4]. To check well-definedness directly, the Pauli exponent graph of the latter has columns
$$
       \binom{I_2}{(k/2)K}\quad\text{over }\mathbb F_p[x^{\pm1},y^{\pm1}]
$$
in the $X,Z$ convention of [4, (4)]. The commutator form on generators is thus $kK$, using the coefficient convention of §3. A stack with a diagonal species matrix $A$ has form $A\otimes K$.

Any isometry of species matrices gives an isomorphism by taking the indicated products at each edge. The generator orders are preserved, all intra-product factors commute, and the presentation has no hidden relations by independence of the shift components. Both directions are local. A hyperbolic pair $\langle k,-k\rangle$ gives the zero class since the two graphs are complementary commutants ($\det K=4$ is a unit). This proves descent to the ordinary Witt groups of odd finite fields, without assuming the equivalence maps one studies must be Clifford. Together we have a homomorphism
$$
    \Phi:\ (\mathbb Z/8\oplus\mathbb Z/2)\ \oplus\
                \bigoplus_{p\ {\rm odd}}W(\mathbb F_p)
       \longrightarrow \mathrm{Br}_2 .
$$

\newpage

## 16. What a kernel element would have to look like

Theorems 4.12 and 6.11 of [4] and the computations above give, in multiplicative notation for square classes,
$$
 I\big(\Phi(a,b,(q_p))\big)
       =\left[2^{a+b}\prod_{p\ {\rm odd}}p^{\dim q_p}\right],
$$
where $a,b$ are in the basis $S,D_2$. This proves the number-of-anyons formula of [4, Conjecture 7.4] for these stacks with their specified string theories. We use only the counts in [2, 4] and their products. We do not assume that every theory on a given algebra has the same count modulo squares.

If the image is zero, $a+b$ and all the odd-prime dimensions are even by unique factorization. At each odd prime the even part of $W(\mathbb F_p)$ consists of zero and the class of $\langle1,-\nu_p\rangle$ for a nonsquare $\nu_p$. Indeed a nonsingular binary form represents every nonzero field element: the sets of values of the first term and the target minus the second each have $(p+1)/2$ elements, hence intersect. Thus any form of dimension at least three admits a nonzero isotropic vector and splits off a hyperbolic plane. A remaining binary anisotropic form can be diagonalized starting with a vector of value one. It is exactly of the stated type up to rescaling the second variable. Twice that form is hyperbolic by splitting a plane and checking the residual determinant square class.

Double the proposed kernel element. Only $2a S$ survives in the image, so $4\mid a$. Thus $b=0$, and the only possible two-primary contribution is zero or $4S=F$. The case without odd primes is settled by §15. This proves both directions of the reduction in §1. In particular an affirmative independence result would prove injectivity, whereas **one** cancellation would disprove it. No surjectivity claim is involved.

\newpage

## 17. Reproduction and independent checks

The finite part of §§8–9 can be reproduced by the following pseudocode, fleshed out in **signs.py**. Hold the initial signs fixed for the final coefficient and change the working signs for later letters. A prefix $X_1 X_2$ contributes sign $c(X_1,d)c(X_2,X_1^{-1}d)$ when moving an $F$ through it; the argument denotes the sign flips, not an operator product.

~~~text
for each choice of left signs:
   prefix = []; phase = 0; mask = empty
   for letter with exponent p in {+1,-1}:
      if p=-1: append inverse bare letter to prefix
      evaluate its section 7 multiplier after prefix flips
      for an inverse negate phase and reverse multiplier factors
      accumulate phase
      for each F_j of multiplier in order:
          add 4 if prefix conjugation of F_j gives minus
          add 4 if j+1 is in mask; toggle j in mask
      if p=+1: append bare letter to prefix
   compare (phase modulo 8, mask) with sections 8-9
~~~

The enumeration includes 1,520 ordered pair sectors. Seven deliberately altered assignments fail. **clock.py** instead multiplies in the parent clock representation, using $X$ before $Z$, with exact dyadic cyclotomic coefficients. For products of unbarred hops record a phase and a shift $u$ (clock pattern $Mu$). Reduce $Ku$ coefficientwise modulo $2n$ by subtracting $L_n t$ from $u$ with $L_n=(n/2)L$ and $K L_n=2nJ$. Use $t=J^{-1}\lfloor Ku/(2n)\rfloor$. This removes a parent condensate on the right [2, (14), (124), (301), (305)–(306)]. Its canonical word carries no phase: $L_n^\dagger M L_n$ is entrywise divisible by $2n$, by direct multiplication. Undo the crossing phase $(M(u-L_nt))\cdot L_nt$ in units of $\lambda$. The condensate is one after restriction.

The clock check includes 672 seam pairs, the sign-sector formula on the six modified hop types, all four translated generator families in a five-by-five offset window, and tests of §11. **figure.py** checks the complete Laurent matrix against the independent TeX data of [3]. **flips.py** checks the phases and involution corrections on small systems. The finite tests do not certify the general locality arguments or any cited preprint.

\newpage

## 18. Scope and references

Our starting points were the counting question in [4, §7], the lifting question in [2, §6], and the relation between stable algebra classes and Witt equivalence in [1, Remark 5.2]. Related conjectural QCA statements appear in [6, §IV]. The test in §1 concerns the specific homomorphism of §15. It asks about arbitrary bounded-spread equivalences with arbitrary finite-dimensional on-site ancillas. Even demonstrating independence within Clifford maps does not give the required conclusion. Conversely, a cancellation in this test would concern these representatives and would not rule out an abstract group embedding by some different construction.

We claim neither that every invertible algebra has a canonical anyon theory nor that every QCA realizing a given topological order is a specified pump. In particular the result for $C$ uses the four-state **ISA** in Appendix G of [2], without assuming that a separately constructed Walker–Wang automaton has this boundary algebra. Throughout, actions on local operator algebras are exact. State preparation and quasi-local approximation are different questions.

1. J. Haah, [Invertible subalgebras](https://arxiv.org/pdf/2211.02086v4), §§2–3 and Remark 5.2.
2. Y.-A. Chen, M. Sun, N. Tantivasadakarn, Z. Wang and B. Yang, [Invertible subalgebras for chiral semion topological order](https://arxiv.org/pdf/2610.18953v1), §§2–4, 6 and Appendices A, C, G, October 2026.
3. J. Kwan, D. M. Long and J. Haah, [Nontriviality proof of the three-fermion QCA in 3d](https://arxiv.org/pdf/2612.04519v1), Fig. 1, Theorems 1.1 and 4.2, 2 December 2026. [Versioned source](https://arxiv.org/src/2612.04519v1).
4. B. Yang, [Three-dimensional QCA that are not stably circuits](https://arxiv.org/pdf/2610.40235v2), §§2–4, 6 and 7, 3 November 2026.
5. D. Gross, V. Nesme, H. Vogts and R. F. Werner, [Index theory of one dimensional quantum walks and cellular automata](https://doi.org/10.1007/s00220-012-1423-1), Commun. Math. Phys. **310** (2012), 419–454.
6. W. Shirley, Y.-A. Chen, A. Dua, T. D. Ellison, N. Tantivasadakarn and D. J. Williamson, [Three-dimensional quantum cellular automata from chiral semion surface topological order and beyond](https://arxiv.org/pdf/2202.05442v1), §IV.
