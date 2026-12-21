# Conditionally Optimal Savings over Landau–Vishkin for Pattern Matching with Edits

**Tomasz Kociumaka** (Max Planck Institute for Informatics, SIC, Saarbrücken, Germany, tomasz.kociumaka@mpi-inf.mpg.de)  
**Jakob Nogler** (Massachusetts Institute of Technology, Cambridge, United States, jnogler@mit.edu)

21 December 2026 · **[PDF](main.pdf)** · LaTeX sources: [`main.tex`](main.tex)

## Abstract

In pattern matching with edits, we are given a pattern $P$ of length $m$, a text $T$ of length $n\ge m$ and a threshold $k$, and we ask for the starting positions of all fragments of $T$ at edit distance at most $k$ from $P$ (the $k$-edit occurrences of $P$ in $T$). For $k\ge\sqrt m$, the $O(nk)$ algorithm of Landau and Vishkin (J. Algorithms 1989) remains the fastest known: the algorithms designed for small thresholds, culminating in time $\tilde O(n+k^3\cdot n/m)$ by Kociumaka ([arXiv 2026](https://arxiv.org/abs/2611.37493)), do not beat it there. This work shows that a polynomial saving over $O(nk)$ is possible and, conditionally, determines the optimal saving up to subpolynomial factors.

First, we give a deterministic algorithm that reports all $k$-edit occurrences in time

$$\tilde O(nk^{4/3}/m^{1/3})\qquad\text{for }m^{2/5}\le k\le m,$$

that is, with a saving of $(m/k)^{1/3}$ over $O(nk)$ up to polylogarithmic factors; for $k\le m^{2/5}$, the $\tilde O(n+k^3\cdot n/m)$ algorithm is at least as fast. Second, we match this bound from below: assuming the four-list Orthogonal Vectors Hypothesis, for every rational $1/2\le\kappa<1$ and $k=\Theta(m^\kappa)$, even deciding whether a binary text of length $n=2m$ contains a $k$-edit occurrence requires time $nk^{4/3-o(1)}/m^{1/3}$, also for randomized algorithms. For rational $3/8<\kappa\le1/2$, the lower bound is $k^{8/3-o(1)}$; the bounds differ for $m^{1/3}<k<\sqrt m$.

Independently, an anonymous manuscript proved a conditional lower bound of $k^{8/3-o(1)}$ for reporting with $m=\Theta(k^2)$ and $n=O(m)$, over an alphabet whose size grows with the input (*Pattern Matching with Edits: A Conditional Barrier at Exponent 8/3 and Four Quadratic Cases*, [anonymath.ai R732C991NRV8](https://anonymath.ai/papers/R732C991NRV8), 18 December 2026). Our lower bound gives the same exponent even for decision over a binary alphabet, and it extends to all $k=\Theta(m^\kappa)$ with $3/8<\kappa<1$.

## How This Work Was Produced

The results and their proofs were obtained by OpenAI GPT 6.3 Astra, first through [nonstopprover.org](https://nonstopprover.org/) and then using a local Codex harness, in which some subagents ran GPT 6.2 Sol. The first polynomial saving over $O(nk)$, for $k=\Theta(\sqrt m)$, was obtained on 12 December 2026, and the almost matching upper and lower bounds for $k\ge\sqrt m$ on 18 December 2026. The paper was written with Claude Opus 5.5, consulting Claude Fable 5.2. For public release, we then revised the abstract and the introduction according to our judgement.

We, the human authors (or, perhaps more accurately, prompters and editors), take no credit for the ideas behind the proofs. We are releasing this work now because a similar lower bound has been released publicly (see above). We expressly welcome feedback and improvements, including stronger results (especially for $\sqrt[3]{m}<k<\sqrt m$, where our bounds do not match), formalization in Lean, and simplifications of the algorithm and the proofs. We will gladly update this manuscript in response, and contributions that lead to changes will be acknowledged in later versions. We are also open to collaboration with researchers who have expertise in this problem, whether from earlier work or from studying this paper in depth. We are willing to take the lead in developing an understanding of the proofs and curating their presentation.

## Contributing

This repository holds the stable sources and the PDF of the paper. AI-generated improvements should be submitted here as pull requests.

## Building

Run `latexmk -pdf main.tex` in the repository root (pdfLaTeX and BibTeX).
