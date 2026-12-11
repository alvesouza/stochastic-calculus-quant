# Unit 08 - Algorithmic and adjoint differentiation (AAD)

> **Class** - 08 (deck: Aula/class-08/class-08-aad.pdf; lab: Labs/lab-08-aad/)
> **Main book** - Henrard (HE), *Interest Rate Modelling in the Multi-Curve Framework*, Appendix C.3 "Algorithmic differentiation" (the only AAD text on disk); Glasserman (GL) 7.2 (pathwise estimates, which is what AAD differentiates)
> **Other refs** - Giles & Glasserman, "Smoking adjoints: fast Monte Carlo Greeks", *Risk* (2006); Capriotti & Giles, survey of AAD in finance: <https://ar5iv.arxiv.org/html/1107.1831>; Giles, AAD review: <https://people.maths.ox.ac.uk/gilesm/files/AAD_Review.pdf>; Savine, *Modern Computational Finance: AAD and Parallel Simulations* (Wiley, 2018) — **not on disk**; its C++17 companion code is free: <https://github.com/asavine/CompFinance>. Put the free papers in `Leituras/`.
> **Model course** - NYU Tandon FRE 6931 "Algorithmic Differentiation and Adjoint Methods in Finance" (Luca Capriotti, Spring 2022; syllabus <https://engineering.nyu.edu/sites/default/files/2022-01/syllabus%20%284%29.pdf>): its outline (AD and computational graphs, tangent and adjoint modes, "Smoking adjoints", operator overloading vs source transformation, AAD+MC, payout regularisation, AAD and calibration via the implicit function theorem) is the topic order here. Ivy anchors without public AAD syllabi: Columbia IEOR E4724 and MATH GR5030 (Capriotti)

---
## Learning goals
- Represent a pricer as a **computational graph** and differentiate it in **tangent** (forward) and **adjoint** (reverse) mode.
- Implement a minimal reverse-mode **tape** with operator overloading and explain its memory cost.
- State the **cost result**: a full gradient in adjoint mode costs a bounded multiple of one pricing, independent of the number of inputs.
- Combine AAD with pathwise MC ("Smoking adjoints"), regularise discontinuous payoffs, and push sensitivities through a calibration with the **implicit function theorem**.

## Key concepts

**Computational graph.** A program evaluates intermediates $v_i=\varphi_i\bigl(v_{j}\bigr)_{j\prec i}$ from inputs $x\in\mathbb R^n$ to outputs $y\in\mathbb R^m$. Each $\varphi_i$ is elementary ($+,\times,\exp,\log,\max,\dots$) with known local partials $\partial\varphi_i/\partial v_j$.

**Tangent mode.** Seed $\dot x=e_k$ and propagate forward:
$$
\dot v_i=\sum_{j\prec i}\frac{\partial\varphi_i}{\partial v_j}\,\dot v_j\quad\Rightarrow\quad \dot y=J\,\dot x .
$$
One sweep gives one column of the Jacobian $J$: cost $\approx n\times$ (a small multiple of) the primal. Equivalent to an exact, bump-free finite difference.

**Adjoint mode.** Run the primal, record the graph (the **tape**), seed $\bar y=e_l$ and sweep backwards:
$$
\bar v_j=\sum_{i\succ j}\bar v_i\,\frac{\partial\varphi_i}{\partial v_j}\quad\Rightarrow\quad \bar x=J^\top\bar y .
$$
One reverse sweep gives a full **row** (gradient of one output w.r.t. all inputs).

**Cost result.** For a scalar output, the adjoint gradient costs at most a small constant times the primal evaluation, independent of $n$; Capriotti & Giles and Giles' review cite a bound of about $4\times$ in operation counts. In practice, operator-overloading tapes add memory traffic, so measure the ratio (the lab target is $\le5$, flat in $n$) while bump-and-revalue grows linearly in $n$.

**Tape and memory.** Each recorded node stores its parents' indices and local partials. Memory is proportional to the number of operations of the primal: for MC, record and sweep **one path at a time**, accumulate $\bar\theta$ across paths, then rewind the tape (path-wise adjoint). Checkpointing trades recomputation for memory on long time-stepping loops.

**AAD and pathwise MC ("Smoking adjoints").** For an Euler scheme $X_{k+1}=F_k(X_k,\theta)$ with payoff $P(X_N)$,
$$
\frac{\partial P}{\partial X_0}=\frac{\partial P}{\partial X_N}D_{N-1}\cdots D_0,\qquad D_k=\frac{\partial F_k}{\partial X_k}.
$$
Forward mode multiplies matrices ($O(d^3)$ per step for $d$ state variables, all inputs); adjoint mode multiplies a row vector backwards, $\bar X_k=\bar X_{k+1}D_k$ ($O(d^2)$ per step), giving all deltas at once. This is the Giles–Glasserman LMM result. AAD inherits the **pathwise** method's requirement: the payoff must be Lipschitz.

**Payoff regularisation.** Replace a digital $\mathbb 1_{\{x>K\}}$ by a call spread $\bigl[(x-K+\varepsilon)^+-(x-K-\varepsilon)^+\bigr]/(2\varepsilon)$ or a sigmoid; with a smooth density, the symmetric call spread has bias $O(\varepsilon^2)$ and pathwise variance $O(\varepsilon^{-1})$. Choose $\varepsilon$ by the bias–variance trade-off, or switch to LR near the kink (Unit 7).

**Calibration and the implicit function theorem.** Calibrated parameters $\theta^*(m)$ solve $R(\theta,m)=0$ (e.g. the first-order conditions of a least-squares fit to market quotes $m$). If $\partial_\theta R$ is invertible,
$$
\frac{d\theta^*}{dm}=-\bigl(\partial_\theta R\bigr)^{-1}\partial_mR,\qquad
\frac{dV}{dm}=\partial_mV-\lambda^\top\partial_mR,\quad\text{where }\lambda^\top\partial_\theta R=\partial_\theta V .
$$
One linear solve for $\lambda$ (adjoint of the calibration) gives the risk to every market quote without re-calibrating. This is how DV01s and vega buckets are computed in Units 12 and 14.

**Implementation choices.** Operator overloading (a `Number` type recording to a global or thread-local tape; easy, generic) vs source transformation (generated adjoint code; faster, harder to maintain). Expression templates reduce tape size by collapsing an expression into one node.

## Common pitfalls
- Differentiating through `if (x > K)` branches: AAD returns the derivative of the branch taken, i.e. zero for a digital. Smooth first.
- Forgetting to reset adjoints between outputs, or the tape between paths (memory grows without bound).
- Mixing `double` and `Number` silently: a cast to `double` cuts the graph and the derivative becomes 0.
- Comparing AAD with FD using a too-large bump and blaming AAD for the mismatch.
- Differentiating an iterative solver (Newton, bisection) step by step instead of applying the implicit function theorem at the solution.
- Global tapes and threads: each thread needs its own tape.

## Code patterns

Python: a 20-line reverse-mode tape for checking hand-written adjoints.
```python
import math
class Var:
    tape = []
    def __init__(self, v, parents=()):
        self.v, self.parents, self.adj = v, parents, 0.0; Var.tape.append(self)
    def __add__(a, b): b = b if isinstance(b, Var) else Var(b); return Var(a.v + b.v, ((a, 1.), (b, 1.)))
    def __mul__(a, b): b = b if isinstance(b, Var) else Var(b); return Var(a.v * b.v, ((a, b.v), (b, a.v)))
    __radd__, __rmul__ = __add__, __mul__
def exp(a): e = math.exp(a.v); return Var(e, ((a, e),))
def backward(y):
    y.adj = 1.0
    for node in reversed(Var.tape):
        for p, d in node.parents: p.adj += d * node.adj
```

C++20 (`Labs/qlib/include/qlib/aad.hpp`): node arena + operator-overloaded `Number`.
```cpp
namespace qlib::aad {
struct Node { int p[2]; double d[2]; double adj; };          // at most two parents
inline thread_local std::vector<Node> tape;
struct Number {
    double v; int i;
    explicit Number(double x) : v(x), i(push(-1, 0, -1, 0)) {}
    Number(double x, int idx) : v(x), i(idx) {}
    static int push(int a, double da, int b, double db) {
        tape.push_back({{a, b}, {da, db}, 0.0}); return int(tape.size()) - 1;
    }
};
inline Number operator*(Number a, Number b) { return {a.v * b.v, Number::push(a.i, b.v, b.i, a.v)}; }
inline Number exp(Number a) { const double e = std::exp(a.v); return {e, Number::push(a.i, e, -1, 0)}; }
inline void backward(const Number& y) {
    tape[y.i].adj = 1.0;
    for (int k = y.i; k >= 0; --k)
        for (int j = 0; j < 2; ++j) if (tape[k].p[j] >= 0) tape[tape[k].p[j]].adj += tape[k].d[j] * tape[k].adj;
}
}  // namespace qlib::aad
```

## Self-check questions
1. For $y=\exp(x_1x_2)+x_1$, write the graph, the tangent sweep and the adjoint sweep by hand.
2. Why does adjoint mode cost (roughly) one primal per output and tangent mode one primal per input?
3. In a 50-asset basket MC, how many sweeps give all deltas and vegas by FD, by tangent mode and by adjoint mode?
4. Why must the tape be rewound per path in a pathwise-adjoint MC, and what is accumulated across paths?
5. Derive the bias of the call-spread smoothing of a digital as $\varepsilon\to0$.
6. Derive $dV/dm$ through a calibration with the implicit function theorem and show where the single adjoint solve appears.
7. What goes wrong if a `Number` is converted to `double` inside the payoff?
