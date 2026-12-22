---
title: Technical Writing Testbed
date: 2026-12-02
summary: Testing mathematical notation, proofs, code, citations, notebooks and interactive figures.
draft: true
---

Research exploration: openly discussing assumptions, limitations and future directions

## Mathematical environments

!!! definition "Definition — Sigmoid"
    The sigmoid is $\sigma(x)=1/(1+e^{-x})$.

<a id="thm-sigmoid"></a>

!!! theorem "Theorem — Sigmoid derivative"
    The derivative satisfies

    \begin{equation}\label{eq:sigmoid}
    \sigma'(x)=\sigma(x)(1-\sigma(x)).
    \end{equation}

??? proof "Show proof"
    Differentiate $(1+e^{-x})^{-1}$ using the chain rule.

    $$\sigma'(x)=\frac{e^{-x}}{(1+e^{-x})^2}.$$

    Substituting the definition gives the result. $\square$

!!! lemma "Lemma — Bound"
    Since $0<\sigma(x)<1$, the derivative is at most $1/4$.

!!! proposition "Proposition — Monotonicity"
    The sigmoid is strictly increasing.

See [the theorem](#thm-sigmoid) and equation $\eqref{eq:sigmoid}$.

## Annotated implementation

<div class="annotation-grid" markdown="1">
<div markdown="1">
The logistic function maps real numbers into $(0,1)$.

$$\sigma(x)=\frac{1}{1+e^{-x}}$$
</div>
<div markdown="1">
```python
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))
```
</div>
</div>

## Interactive Plotly figure

<iframe src="activation.html" title="Interactive sigmoid slope" height="460" loading="lazy"></iframe>

## Interactive learning demonstration

<iframe src="perceptron.html" title="Perceptron training demonstration" height="520" loading="lazy"></iframe>

## Citations and footnotes

The perceptron was introduced in classic work [@rosenblatt1958]. This is a footnote example.[^note]

[^note]: Footnotes are automatically numbered by Markdown Extra.

## Jupyter notebook

[View rendered notebook](example.notebook.html) or [download source](example.ipynb).
