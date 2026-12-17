# When does Pleccative addition associate?

**Result status:** proved from the v1.0 operation rules; independently checked by the repository test suite over a finite range.

## The theorem

Let
\[
\mathbb P=\{0\}\sqcup\{s[m]:s\in C_3,\ m\in\mathbb N_{>0}\},
\]
with the addition rule in the [v1.0 specification](../docs/PLECCATIVE_NUMBER_THEORY_V1.md).

For any \(x,y,z\in\mathbb P\), exactly one of the following applies:

1. If at least one operand is zero, or the nonzero operands use at most two distinct signs, then
   \[
   (x\oplus y)\oplus z=x\oplus(y\oplus z).
   \]
2. If all three operands are nonzero and have three distinct signs, write them in their given order as
   \[
   x=s[a],\qquad y=t[b],\qquad z=u[c],
   \]
   where \(s,t,u\) are pairwise distinct. Then
   \[
   \boxed{(x\oplus y)\oplus z=x\oplus(y\oplus z)
   \quad\Longleftrightarrow\quad b\ge a+c.}
   \]

The criterion is **position-sensitive**: it is the magnitude of the middle operand that must dominate the sum of the outer magnitudes. Permuting the operands changes which magnitude occupies the middle position.

## Proof

### 1. Triples with at most two nonzero signs

Fix two distinct signs \(s,t\). The set
\[
L_{s,t}=\{0\}\cup\{s[n]:n>0\}\cup\{t[n]:n>0\}
\]
is closed under \(\oplus\).

Define
\[
\phi(0)=0,\qquad \phi(s[n])=n,\qquad \phi(t[n])=-n.
\]
A direct check of the three cases in the addition rule shows
\[
\phi(p\oplus q)=\phi(p)+\phi(q).
\]
Thus \(\phi\) identifies \((L_{s,t},\oplus)\) with \((\mathbb Z,+)\), so addition is associative on this set. A triple with fewer than two nonzero signs is included in the same argument. Zero is the identity and causes no exception.

### 2. Triples with three distinct signs

Let \(s,t,u\) be pairwise distinct and let \(a,b,c>0\). Put
\[
L=(s[a]\oplus t[b])\oplus u[c],\qquad
R=s[a]\oplus(t[b]\oplus u[c]).
\]

Applying the addition definition twice gives the following exact values.

For the left bracketing:
\[
L=
\begin{cases}
s[a-b-c],&a>b+c,\\
t[b-a-c],&b>a+c,\\
u[c-|a-b|],&c>|a-b|,\\
0,&c=|a-b|.
\end{cases}
\]

For the right bracketing:
\[
R=
\begin{cases}
s[a-|b-c|],&a>|b-c|,\\
t[b-a-c],&b>a+c,\\
u[c-a-b],&c>a+b,\\
0,&a=|b-c|.
\end{cases}
\]

The cases in each display are mutually exclusive and exhaustive for positive \(a,b,c\).

**Sufficiency.** If \(b>a+c\), both expressions equal \(t[b-a-c]\). If \(b=a+c\), the left expression is zero because \(c=|a-b|\), and the right expression is zero because \(a=|b-c|\). Hence \(b\ge a+c\) implies \(L=R\).

**Necessity.** Suppose \(b<a+c\).

- If \(c>a+b\), then
  \[
  L=u[c-|a-b|],\qquad R=u[c-a-b].
  \]
  Both magnitudes are positive, but they differ because \(|a-b|<a+b\).
- Otherwise \(c\le a+b\). If \(a>b+c\), then
  \[
  L=s[a-b-c],\qquad R=s[a-|b-c|].
  \]
  These magnitudes differ because \(b+c>|b-c|\).
- In the remaining case, \(a\le b+c\), \(b<a+c\), and \(c\le a+b\). These inequalities imply \(c\ge|a-b|\). If equality holds, then \(a=b+c\) (the alternative \(b=a+c\) is excluded by the assumption), so \(L=0\). To see that \(R\ne0\), split according to the comparison of \(b\) and \(c\): if \(b=c\), then \(t[b]\oplus u[c]=0\) and \(R=s[a]\); if \(b>c\), then the inner sum is \(t[b-c]\) and \(a=b+c>b-c\), so \(R=s[2c]\); if \(c>b\), then the inner sum is \(u[c-b]\) and \(a=b+c>c-b\), so \(R=s[2b]\). All three results are nonzero.

  If \(c>|a-b|\), then \(L\) is a nonzero element with sign \(u\). If \(c=a+b\), the right bracketing is zero. If \(c<a+b\), the inequalities \(b<a+c\) and \(c<a+b\) imply \(a>|b-c|\), so the right bracketing is nonzero with sign \(s\). In either case \(L\ne R\), because the outputs are either zero versus nonzero or have distinct signs.

Thus \(L=R\) is impossible when \(b<a+c\). Combining both directions proves the criterion.

## Exact finite counts implied by the theorem

Let \(N\ge1\), and restrict every nonzero magnitude to \(\{1,\ldots,N\}\).

There are \(6N^3\) ordered triples using all three signs. For a fixed middle magnitude \(b\), the number of positive outer pairs \((a,c)\) with \(a+c\le b\) is
\[
\sum_{a=1}^{b-1}(b-a)=\frac{b(b-1)}2.
\]
Summing over \(b=1,\ldots,N\), then accounting for the six sign orders, gives
\[
\#\{\text{associative, all-three-sign triples}\}
=6\sum_{b=1}^{N}\frac{b(b-1)}2
=N^3-N.
\]

Therefore
\[
\boxed{\#\{\text{non-associative ordered triples}\}=5N^3+N.}
\]

The full universe has \(3N+1\) elements, so the total number of ordered triples is \((3N+1)^3\). Consequently,
\[
\boxed{\#\{\text{associative ordered triples}\}=(3N+1)^3-(5N^3+N).}
\]

For \(N=8\):
- all-three-sign triples: \(6(8^3)=3{,}072\);
- associative among them: \(8^3-8=504\);
- non-associative: \(5(8^3)+8=2{,}568\);
- all ordered triples: \(25^3=15{,}625\);
- associative ordered triples: \(15{,}625-2{,}568=13{,}057\).

These are exact consequences of the theorem, not merely observed outputs from a finite search. The executable checker and unit tests provide an independent implementation-level cross-check.

## Reproducibility

From the repository root:

\`\`\`bash
python3 pleccative_sandbox.py --max-mag 8
python3 -m unittest discover -s tests -v
\`\`\`

The unit test checks every ordering of the three signs over a finite magnitude box. This catches implementation regressions; the proof above establishes the result for all positive integer magnitudes.

## Scope and terminology

This theorem classifies **three-term associativity**. It does not make the full addition operation associative, and it does not turn the structure into a ring or a standard semiring. It also does not establish historical novelty. The project remains an explicitly defined algebraic model whose relationship to existing literature requires separate study.
