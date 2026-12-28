# Pattern Matching with Edits

This repository holds the stable sources and PDFs of three papers: the main paper in [`main/`](main/) and two addenda in [`addendum/`](addendum/) and [`long-texts/`](long-texts/).

## Conditionally Optimal Savings over Landau–Vishkin for Pattern Matching with Edits

**Tomasz Kociumaka** (Max Planck Institute for Informatics, SIC, Saarbrücken, Germany, tomasz.kociumaka@mpi-inf.mpg.de)  
**Jakob Nogler** (Massachusetts Institute of Technology, Cambridge, United States, jnogler@mit.edu)

21 December 2026 · **[PDF](main/large-thresholds.pdf)** · LaTeX sources: [`main/`](main/)

### Abstract

In pattern matching with edits, we are given a pattern $P$ of length $m$, a text $T$ of length $n\ge m$ and a threshold $k$, and we ask for the starting positions of all fragments of $T$ at edit distance at most $k$ from $P$ (the $k$-edit occurrences of $P$ in $T$). For $k\ge\sqrt m$, the $O(nk)$ algorithm of Landau and Vishkin (J. Algorithms 1989) remains the fastest known: the algorithms designed for small thresholds, culminating in time $\tilde O(n+k^3\cdot n/m)$ by Kociumaka ([arXiv 2026](https://arxiv.org/abs/2611.37493)), do not beat it there. This work shows that a polynomial saving over $O(nk)$ is possible and, conditionally, determines the optimal saving up to subpolynomial factors.

First, we give a deterministic algorithm that reports all $k$-edit occurrences in time

$$\tilde O(nk^{4/3}/m^{1/3})\qquad\text{for }m^{2/5}\le k\le m,$$

that is, with a saving of $(m/k)^{1/3}$ over $O(nk)$ up to polylogarithmic factors; for $k\le m^{2/5}$, the $\tilde O(n+k^3\cdot n/m)$ algorithm is at least as fast. Second, we match this bound from below: assuming the four-list Orthogonal Vectors Hypothesis, for every rational $1/2\le\kappa<1$ and $k=\Theta(m^\kappa)$, even deciding whether a binary text of length $n=2m$ contains a $k$-edit occurrence requires time $nk^{4/3-o(1)}/m^{1/3}$, also for randomized algorithms. For rational $3/8<\kappa\le1/2$, the lower bound is $k^{8/3-o(1)}$; the bounds differ for $m^{1/3}<k<\sqrt m$.

Independently, an anonymous manuscript proved a conditional lower bound of $k^{8/3-o(1)}$ for reporting with $m=\Theta(k^2)$ and $n=O(m)$, over an alphabet whose size grows with the input (*Pattern Matching with Edits: A Conditional Barrier at Exponent 8/3 and Four Quadratic Cases*, [anonymath.ai R732C991NRV8](https://anonymath.ai/papers/R732C991NRV8), 18 December 2026). Our lower bound gives the same exponent even for decision over a binary alphabet, and it extends to all $k=\Theta(m^\kappa)$ with $3/8<\kappa<1$.

### How This Work Was Produced

The results and their proofs were obtained by OpenAI GPT 6.3 Astra, first through [nonstopprover.org](https://nonstopprover.org/) and then using a local Codex harness, in which some subagents ran GPT 6.2 Sol. The first polynomial saving over $O(nk)$, for $k=\Theta(\sqrt m)$, was obtained on 12 December 2026, and the almost matching upper and lower bounds for $k\ge\sqrt m$ on 18 December 2026. The paper was written with Claude Opus 5.5, consulting Claude Fable 5.2. For public release, we then revised the abstract and the introduction according to our judgement.

We, the human authors (or, perhaps more accurately, prompters and editors), take no credit for the ideas behind the proofs. We are releasing this work now because a similar lower bound has been released publicly (see above). We expressly welcome feedback and improvements, including stronger results (especially for $\sqrt[3]{m}<k<\sqrt m$, where our bounds do not match), formalization in Lean, and simplifications of the algorithm and the proofs. We will gladly update this manuscript in response, and contributions that lead to changes will be acknowledged in later versions. We are also open to collaboration with researchers who have expertise in this problem, whether from earlier work or from studying this paper in depth. We are willing to take the lead in developing an understanding of the proofs and curating their presentation.

## Addendum: Near-Linear Pattern Matching with Edits beyond the Cube Root

28 December 2026 · **[PDF](addendum/near-linear-addendum.pdf)** · LaTeX sources: [`addendum/`](addendum/)

This addendum replaces the earlier addendum on thresholds between the cube root and the square root.

### Abstract

In pattern matching with edits, we are given a pattern $P$ of length $m$, a text $T$ of length $n\ge m$ and a threshold $k$, and we ask for the starting positions of all fragments of $T$ at edit distance at most $k$ from $P$. The algorithm of Kociumaka ([arXiv 2026](https://arxiv.org/abs/2611.37493)) runs in time $\tilde O(n+k^3\cdot n/m)$, which is near-linear for $k\le m^{1/3}$. The companion paper above gives an algorithm with running time $\tilde O(nk^{4/3}/m^{1/3})$, which is faster for $k>m^{2/5}$.

In this addendum, we give a deterministic algorithm that runs in time

$$\tilde O\bigl(n+(n/m)\cdot k^{11/4}\bigr).$$

For every starting position, it reports the minimum edit distance from $P$ to a fragment of $T$ starting there, capped at $k+1$. The running time is near-linear for $k\le m^{4/11}$, beyond $m^{1/3}$, and it improves polynomially on both earlier algorithms for $k=\Theta(m^\kappa)$ with $1/3<\kappa<8/17$. For $3/8<\kappa\le1/2$, the companion paper proves a lower bound of $(n/m)\cdot k^{8/3-o(1)}$ under the four-list Orthogonal Vectors Hypothesis, so $11/4$ cannot be improved below $8/3$.

Like the algorithm of Kociumaka, ours splits the text into $O(n/m)$ windows of length $O(m)$. We reduce the time per window from $\tilde O(m+k^3)$ to $\tilde O(m+k^{11/4})$. In each window, one of two cases applies. In the first case, all fragments within distance $k$ of $P$ start in $O(k)$ short intervals. Checking them separately would take $\tilde O(k^2)$ time per interval, so we share work between them. If $P$ has few distinct short substrings, the same comparisons recur in many intervals, and we precompute them. Otherwise, some short substring of $P$ can serve as an anchor for many intervals: every optimal alignment starting there matches the occurrences of this substring exactly, and only the gaps between them remain to be compared.

In the second case, $P$ and the relevant part of the window are both close to the same periodic string, and we need to compare them under many different shifts. If a block of this periodic string resembles only few of its own shifted copies, then optimal alignments have little freedom, and the distances have short descriptions that are cheap to process. Otherwise, the block is nearly a repetition of a much shorter string. Nearby shifts then lead to nearly the same comparison, so we update the distances from one shift to the next and recompute them only at regular intervals, chosen to balance the cost of the updates and the recomputations.

### How This Work Was Produced

The result and its proof were obtained between 23 and 27 December 2026 by Codex agents running GPT 6.3 Astra and GPT 6.2 Sol. Two groups of agents, one directed by Tomasz Kociumaka and the other by Jakob Nogler, built on the algorithm of the companion paper above and shared their progress through a private Git repository. The text was written with Claude Opus 5.5 and 5.6, which asked the GPT agents for clarification through the same repository. The human contributors take no credit for the ideas behind the proofs. As explained for the companion paper, they welcome feedback, improvements and collaboration.

## Addendum: Pattern Matching with Edits: Binary Lower Bounds for Long Texts and Real Exponents

22 December 2026 · **[PDF](long-texts/long-texts-addendum.pdf)** · LaTeX sources: [`long-texts/`](long-texts/)

### Abstract

In pattern matching with edits, we are given a pattern $P$ of length $m$, a text $T$ of length $n\ge m$ and a threshold $k$, and we ask whether some fragment of $T$ is at edit distance at most $k$ from $P$. In a companion paper, we showed that, under the four-list Orthogonal Vectors Hypothesis, for every rational $3/8<\kappa<1$, $k=\Theta(m^\kappa)$ and $n=2m$, deciding this for binary strings requires time $m^{b(\kappa)-o(1)}$, where $b(\kappa)=\min(8\kappa/3,(2+4\kappa)/3)$.

In this addendum, we extend that lower bound to all fixed real $3/8<\kappa<1$ and to long texts: for every fixed real $\nu\ge1$ and $n=\Theta(m^\nu)$, the decision version over a binary alphabet requires time

$$\frac nm\cdot\min\bigl(k^{8/3},m^{2/3}k^{4/3}\bigr)^{1-o(1)}$$

for randomized algorithms. For $\kappa\ge1/2$, this matches the algorithm of the companion paper at every $\nu\ge1$. Long texts are built from blocks of text rows whose guards continue across the blocks. Real exponents are handled by a search over guessed lengths that accepts only a verified quadruple of vectors.

### How This Work Was Produced

This addendum was prompted by the work of a contributor who wishes to remain anonymous. That work, produced with [nonstopprover.org](https://nonstopprover.org/), Gemini 4 Neon and Claude, proves the same hardness under the $h$-OV Hypothesis over five or six letters, for reporting at designated starting positions. Our proof instead extends the reduction of the companion paper above, following two working notes produced with the same local Codex harness. The text was written with Claude Opus 5.5. As for the companion paper, its human authors take no credit for the ideas behind the proofs and welcome feedback, improvements and collaboration.

## Contributing

AI-generated improvements to any of the papers should be submitted here as pull requests.

## Building

Each paper builds in its own folder with pdfLaTeX and BibTeX:

```bash
cd main && latexmk -pdf large-thresholds.tex
```

```bash
cd addendum && latexmk -pdf near-linear-addendum.tex
```

```bash
cd long-texts && latexmk -pdf long-texts-addendum.tex
```
