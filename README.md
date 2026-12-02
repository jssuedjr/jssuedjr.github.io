# Website technical writing guide


SHORT VERSION:::
# Technical writing update
Copy these files into the existing site root, preserving directories. Install the added dependencies in your existing virtual environment: `python -m pip install pymdown-extensions Pygments 'bibtexparser>=1.4,<2' 'nbconvert>=7,<8' 'nbformat>=5,<6'`. Then run `./buildsite.command`. The testbed is a real article and will appear in recent writing; remove its directory before publishing if desired.

Use `!!! theorem "Title"` and four-space indented content; `??? proof "Show proof"` for collapsible blocks. Use fenced code with a language, `[@key]` with a local references.bib, Markdown footnotes, and the annotation-grid example. Equation labels use AMS equation environments; use unique labels. Notebook files in an article directory are exported without execution; link to NAME.notebook.html. Only use trusted local notebooks and HTML. Plotly figures are generated separately using make_figures.py; the included HTML and local Plotly JS work without a CDN. MathJax still uses the existing CDN. The bibliography is a simple numbered citation system, not a full CSL processor. Existing posts should be checked for changes in Markdown math parsing. 

SHORT VERSION END::: 

A reference for writing mathematical, computational and research articles on the GitHub Pages website. The site uses Python Markdown, MathJax 4, Pygments, Plotly and static HTML/CSS/JavaScript; no Python server is needed in production.

## 1. Create an article

Place each article in its own directory under a category:

```text
blog/
  ai-ml/
  math/
  computation/
  quantum/
  philosophy/
  papers/
    technical-writing-testbed/
      post.md
      references.bib
      example.ipynb
      make_figures.py
      activation.html
      perceptron.html
      plotly.min.js
```

The parent directory determines the category. Start `post.md` with YAML front matter:

```yaml
---
title: "The Perceptron from First Principles"
date: 2026-12-20
summary: "Deriving and implementing the perceptron."
---
```

Keep images, code, PDFs, notebooks and figures alongside the article. Use relative links such as `![Experiment](images/result.png)`.

## 2. Mathematical notation

Use `$...$` for inline math and `$$...$$` for display math:

```markdown
Let $x \in \R$.

$$
\sigma(x)=\frac{1}{1+e^{-x}}.
$$
```

Custom MathJax macros include `\R`, `\N`, `\Z`, `\Q`, `\E`, `\P`, `\Var`, `\Cov`, `\Corr`, `\argmax`, `\argmin`, `\ind`, `\KL`, `\MI`, `\tr`, and `\diag`.

### Mathematical environments

Indent the entire environment body by four spaces, including display equations.

```markdown
!!! definition "Definition — Sigmoid Function"
    The sigmoid function is defined as

    $$
    \sigma(x)=\frac{1}{1+e^{-x}}.
    $$

!!! theorem "Theorem — Sigmoid derivative"
    The derivative satisfies $\sigma'(x)=\sigma(x)(1-\sigma(x))$.

!!! lemma "Lemma — Bound"
    The derivative is at most $1/4$.

!!! proposition "Proposition — Monotonicity"
    The sigmoid is strictly increasing.

!!! corollary "Corollary — Range"
    The sigmoid takes values in $(0,1)$.

!!! note "Remark"
    Additional mathematical observations.
```

Titles are manual; automatic theorem numbering is not implemented.

### Collapsible proofs and derivations

```markdown
??? proof "Show proof"
    Differentiate using the chain rule:

    $$
    \sigma'(x)=\frac{e^{-x}}{(1+e^{-x})^2}
              =\sigma(x)(1-\sigma(x)).
    $$

    This proves the result. $\square$

??? derivation "Show derivation"
    Write the intermediate steps here.

??? note "Show solution"
    Write the solution here.
```

These use `pymdownx.details` and native browser details elements. The same pattern works for exercises and supplementary explanations.

### Equation numbering and cross-references

MathJax is configured for AMS numbering. Use unique labels within each article:

```latex
\begin{equation}
\label{eq:sigmoid}
\sigma(x)=\frac{1}{1+e^{-x}}
\end{equation}
```

```markdown
Using equation $\eqref{eq:sigmoid}$, we derive the result.

<a id="thm-sigmoid"></a>

!!! theorem "Theorem — Sigmoid derivative"
    The derivative satisfies $\sigma'(x)=\sigma(x)(1-\sigma(x))$.

See [the theorem](#thm-sigmoid).
```

Check equation numbering and references in the browser after building, especially inside nested environments.

## 3. Syntax highlighting

Specify a language on fenced code blocks. Pygments generates Monokai highlighting in `syntax.css` during the build.

````markdown
```python
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))
```
````

Use language identifiers such as `python`, `rust`, `cpp`, `haskell`, `javascript`, or `lean` where supported by the installed Pygments version. Highlighting does not execute or verify code.

## 4. Side-by-side annotated implementations

Use the `annotation-grid` CSS class and `markdown="1"` to enable Markdown inside HTML containers. The columns stack on smaller screens.

````markdown
<div class="annotation-grid" markdown="1">

<div markdown="1">

### Mathematical formulation

$$
\sigma(x)=\frac{1}{1+e^{-x}}
$$

</div>

<div markdown="1">

### Python implementation

```python
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))
```

</div>

</div>
````

For example, pair the perceptron update $w \leftarrow w+\eta(y-\hat y)x$ with `w += eta * (y - y_hat) * x`.

## 5. Interactive Plotly figures

`activation.html` in the testbed is a generated, standalone Plotly chart of sigmoid curves with selectable slopes (0.25, 0.5, 1, 2, 4). The current file plots the sigmoid itself, not its derivative. `make_figures.py` generates the chart and copies `plotly.min.js` into the same directory. `post.md` embeds the chart with an iframe. The build does not rerun the figure-generation script automatically.

To regenerate the testbed chart from the website root:

```bash
python blog/papers/technical-writing-testbed/make_figures.py
```

### Create a new figure

Save the following as `make_figures.py` in an article directory. This example plots both the sigmoid and its derivative for slope 1.

```python
from pathlib import Path
import numpy as np
import plotly.graph_objects as go

root = Path(__file__).resolve().parent
x = np.linspace(-6, 6, 500)
y = 1 / (1 + np.exp(-x))
fig = go.Figure()
fig.add_scatter(x=x, y=y, name="Sigmoid")
fig.add_scatter(x=x, y=y * (1 - y), name="Derivative")
fig.update_layout(template="plotly_dark", title="Sigmoid and derivative")
fig.write_html(root / "sigmoid.html", include_plotlyjs=True,
               config={"responsive": True}, default_height="420px")
```

Run the script, then embed the generated HTML in `post.md`:

```html
<iframe
    src="sigmoid.html"
    title="Interactive sigmoid function"
    height="460"
    loading="lazy">
</iframe>
```

`include_plotlyjs=True` embeds the entire library in the HTML. To share one local copy among multiple figures in the same directory, use `include_plotlyjs="directory"` or explicitly provide a local `plotly.min.js` as in the testbed. Commit the HTML and any required JS assets. Readers can zoom, pan, hover, toggle traces and download images without running Python.

## 6. Interactive AI and ML demonstrations

The testbed's `perceptron.html` is a separate browser-based learning demonstration using JavaScript and Plotly. Embed it with:

```html
<iframe src="perceptron.html"
        title="Perceptron training demonstration"
        height="520" loading="lazy"></iframe>
```

For future demonstrations, create an HTML file with controls, a Plotly chart, and JavaScript functions implementing the algorithm. Event handlers can update model parameters and redraw the chart with `Plotly.react`. Keep required JS files beside the demonstration. This approach works for gradient descent, Bayesian inference, attention, reinforcement learning and other small browser-side experiments. Arbitrary Python does not execute in GitHub Pages; heavier experiments should be run beforehand.

## 7. Academic citations and bibliographies

Create `references.bib` alongside `post.md`:

```bibtex
@article{rosenblatt1958,
    author = {Rosenblatt, Frank},
    title = {The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain},
    journal = {Psychological Review},
    year = {1958}
}
```

Cite the entry in Markdown:

```markdown
The perceptron was introduced in foundational work [@rosenblatt1958].
```

The generator assigns numbers in first-citation order, links citations to their bibliography entries, and appends a References section. Repeated citations reuse the same number. Unknown keys cause a build error. Use separate `[@key]` citations for multiple references. The current processor formats author, title, journal and year; it is not a full CSL/APA/IEEE processor and does not automatically format DOI links.

### Footnotes

```markdown
This is an important assumption.[^assumption]

[^assumption]: The assumption can be relaxed
    under certain regularity conditions.
```

Markdown Extra handles numbering and navigation.

## 8. Jupyter Notebook integration

Place notebooks directly inside the article directory:

```text
blog/ai-ml/perceptron/
  post.md
  experiments.ipynb
  experiments.notebook.html  # generated
```

The build exports each notebook to `NAME.notebook.html` with nbconvert. It does not execute notebook cells. Run experiments yourself and save outputs before building.

```markdown
[View the experiment](experiments.notebook.html)

[Download the Jupyter notebook](experiments.ipynb)
```

Notebook export is static; live kernels are not provided. Some notebook widgets or external assets may require additional setup. Only include trusted notebooks and HTML.

## 9. Automatic table of contents

Use regular Markdown headings:

```markdown
## Introduction

## Mathematical Formulation

### Assumptions

### Derivation

## Implementation

## Numerical Experiments

## Conclusion
```

The generator builds a linked table of contents from heading levels 2–4 and adds heading permalinks. The article title is supplied by front matter; start article sections at level 2. You do not need to write a separate contents list.

## 10. Build and preview

Activate the existing website virtual environment. Install dependencies using its Python interpreter:

```bash
python -m pip install -r requirements.txt
```

Or install just the new dependencies if the original environment is already working:

```bash
python -m pip install pymdown-extensions Pygments \
    'bibtexparser>=1.4,<2' 'nbconvert>=7,<8' 'nbformat>=5,<6'
```

From the website root:

```bash
./buildsite.command
python3 -m http.server 8000
```

Open <http://localhost:8000/blog/papers/technical-writing-testbed/>. The generator updates article HTML, category listings, blog landing page and homepage Recent Writing. Commit generated HTML and required assets as well as source files for GitHub Pages.

## 11. Testbed checklist

- [ ] Inline and display mathematics, custom macros
- [ ] Definitions, theorems, lemmas, propositions, corollaries and remarks
- [ ] Collapsible proofs and derivations
- [ ] Equation numbering and cross-references
- [ ] Syntax highlighting and nested code blocks
- [ ] Side-by-side annotations and mobile stacking
- [ ] Plotly slope slider, hover, zoom and export
- [ ] Interactive perceptron controls
- [ ] BibTeX citation links and bibliography
- [ ] Footnotes and backlinks
- [ ] Notebook HTML and source links
- [ ] Table of contents and heading anchors
- [ ] Category and homepage updates
- [ ] Existing articles still render correctly

The testbed is a real article; remove it from the published site if you want it to remain private. MathJax uses the existing CDN; local Plotly assets do not need a CDN. This guide documents the current implementation, not a guarantee that all features have passed integrated browser testing. In particular, verify math parsing and nested Markdown in your local preview.

## 12. Infrastructure reference

| File | Role |
| --- | --- |
| `build_blog.py` | Discovers articles and generates pages and listings |
| `technical_writing.py` | Markdown rendering, citations, notebook exports and syntax CSS |
| `blog.css` | Article layout, mathematical environments, annotations and iframe styling |
| `syntax.css` | Generated Pygments styles |
| `mathjax-config.js` | MathJax macros and equation numbering |
| `requirements.txt` | Python dependencies |
| `buildsite.command` | Existing website build entry point |

For inspiration: [Provably Correct Tensor Puzzles](https://srush.github.io/jax-lean/). Interactive Lean proof states and automatic formal verification are not part of the current implementation.
