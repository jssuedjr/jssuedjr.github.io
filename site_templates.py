from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape, StrictUndefined

ENV = Environment(loader=FileSystemLoader(Path(__file__).parent / "templates"),
                  autoescape=select_autoescape(["html"]), undefined=StrictUndefined,
                  trim_blocks=True, lstrip_blocks=True)

def render_template(name, **context):
    return ENV.get_template(name).render(**context)

def render_page(name, *, title, prefix="", active="", body_class="", main_class="", nav_class="", **context):
    return render_template(name, title=title, prefix=prefix, active=active,
                           body_class=body_class, main_class=main_class, nav_class=nav_class, **context)

def sync_home_navigation(homepage):
    import re
    source = homepage.read_text(encoding="utf-8")
    pattern = r'<nav\b[^>]*class="home-nav"[^>]*>.*?</nav>'
    nav = render_template("navigation.html", prefix="", active="main", nav_class="")
    updated, count = re.subn(pattern, lambda _: nav, source, count=1, flags=re.S)
    if count:
        homepage.write_text(updated, encoding="utf-8")
    else:
        print("Homepage navigation not matched; left unchanged.")
