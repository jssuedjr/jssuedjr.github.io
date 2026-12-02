from pathlib import Path
import html
import re
import markdown
import bibtexparser
from nbconvert import HTMLExporter
from pygments.formatters import HtmlFormatter


def render_post(source, directory):
    """Render trusted, locally authored Markdown; never execute notebooks."""
    bib = directory / 'references.bib'
    entries = {}
    if bib.exists():
        entries = {e['ID']: e for e in bibtexparser.loads(bib.read_text(encoding='utf-8')).entries}
    used = []
    def cite(match):
        key = match.group(1)
        if key not in entries:
            raise ValueError(f'{directory}: unknown citation {key}')
        if key not in used:
            used.append(key)
        return f'<a class="citation" href="#ref-{html.escape(key, quote=True)}">[{used.index(key)+1}]</a>'
    # Protect fenced and inline code from citation substitution.
    chunks = re.split(r'(```[\s\S]*?```|~~~[\s\S]*?~~~|`[^`\n]+`)', source)
    for i in range(0, len(chunks), 2):
        chunks[i] = re.sub(r'\[@([\w:.-]+)\]', cite, chunks[i])
    source = ''.join(chunks)
    if used:
        source += '\n\n## References\n\n<ol class="references">\n'
        for key in used:
            e = entries[key]
            label = '. '.join(e.get(k, '') for k in ('author','title','journal','year') if e.get(k))
            source += f'<li id="ref-{html.escape(key, quote=True)}">{html.escape(label)}</li>\n'
        source += '</ol>\n'
    md = markdown.Markdown(extensions=['extra','toc','sane_lists','admonition','codehilite','pymdownx.arithmatex','pymdownx.details','pymdownx.superfences'], extension_configs={'pymdownx.arithmatex':{'generic':True},'codehilite':{'guess_lang':False,'css_class':'highlight'},'toc':{'permalink':True,'toc_depth':'2-4'}})
    body = md.convert(source)
    toc = md.toc if md.toc_tokens else ''
    for notebook in sorted(directory.glob('*.ipynb')):
        exporter = HTMLExporter(template_name='lab')
        exporter.exclude_input_prompt = True
        exporter.exclude_output_prompt = True
        rendered, _ = exporter.from_filename(str(notebook))
        notebook.with_suffix('.notebook.html').write_text(rendered, encoding='utf-8')
    return body, toc


def write_highlight_css(root):
    (root / 'syntax.css').write_text(HtmlFormatter(style='monokai').get_style_defs('.highlight'), encoding='utf-8')
