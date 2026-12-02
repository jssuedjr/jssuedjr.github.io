from pathlib import Path
from datetime import date, datetime
import html
from urllib.parse import quote

import frontmatter
import markdown
from technical_writing import render_post, write_highlight_css


# ============================================================
# Paths
# ============================================================

ROOT = Path(__file__).parent
BLOG_DIRECTORY = ROOT / "blog"
BLOG_INDEX = ROOT / "blog.html"


# ============================================================
# Helpers
# ============================================================

def format_date(value):
    """
    Convert a date from the Markdown front matter into a
    human-readable format.

    Example:
        2026-10-20 -> October 20, 2026
    """

    if isinstance(value, (date, datetime)):
        return value.strftime("%B %d, %Y")

    try:
        parsed_date = datetime.strptime(
            str(value),
            "%Y-%m-%d"
        )

        return parsed_date.strftime("%B %d, %Y")

    except ValueError:
        return str(value)


def load_post(post_directory):
    """
    Read a blog post and return its metadata and Markdown content.
    """

    markdown_file = post_directory / "post.md"

    post = frontmatter.load(markdown_file)

    return post


# ============================================================
# Build individual blog post
# ============================================================

def build_post(post_directory):
    """
    Build:

        blog/<category>/<post>/post.md

    into:

        blog/<category>/<post>/index.html
    """

    post = load_post(post_directory)

    # --------------------------------------------------------
    # Metadata
    # --------------------------------------------------------

    title = post.get("title", "Untitled Post")
    authors = post.get("authors", "")
    post_date = format_date(post.get("date", ""))
    prefix = "../" * len(post_directory.relative_to(ROOT).parts)
    category = post_category(post_directory)
    category_link = (f'<a href="{prefix}blog-categories/{category}.html">{html.escape(BLOG_CATEGORIES[category])}</a>' if category in BLOG_CATEGORIES else "")
    summary = post.get("summary", "")
    paper_title = post.get("paper_title", "")
    pdf = post.get("pdf", "")
    publish_date = format_date(post.get("publish_date", ""))
    topics = post.get("topics", "")

    # --------------------------------------------------------
    # Convert Markdown -> HTML
    # --------------------------------------------------------

    article_html, toc = render_post(post.content, post_directory)

    # --------------------------------------------------------
    # Optional paper information
    # --------------------------------------------------------

    paper_info = ""

    if paper_title or authors or pdf or publish_date:

        paper_info = """
        <section class="paper-info">
            <h2>Paper Information</h2>
        """

        if paper_title:
            paper_info += f"""
            <p>
                <strong>Paper:</strong>
                {html.escape(str(paper_title))}
            </p>
            """

        if publish_date:
            paper_info += f"""
            <p>
                <strong>Publish date:</strong>
                {html.escape(str(publish_date))}
            </p>
            """

        if authors:
            paper_info += f"""
            <p>
                <strong>Authors:</strong>
                {html.escape(str(authors))}
            </p>
            """

        if topics: 
            paper_info += f"""
            <p>
                <strong>Topics:</strong>
                {html.escape(str(topics))}
            </p>
            """

        if pdf:
            paper_info += f"""
            <p>
                <a
                    class="paper-link"
                    href="{html.escape(str(pdf), quote=True)}"
                    target="_blank"
                    rel="noopener noreferrer"
                >
                    View original paper (PDF)
                </a>
            </p>
            """

        paper_info += """
        </section>
        """

    # --------------------------------------------------------
    # Generate page
    # --------------------------------------------------------

    page = f"""<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta
        name="viewport"
        content="width=device-width, initial-scale=1.0"
    >

    <title>{html.escape(str(title))} | Jaime Sued</title>

    <link rel="stylesheet" href="{prefix}styles.css">
    <link rel="stylesheet" href="{prefix}blog.css">


    <link rel="stylesheet" href="{prefix}syntax.css">
    <!-- MathJax configuration -->

    <script src="{prefix}mathjax-config.js"></script>

    <!-- MathJax -->

    <script
        defer
        src="https://cdn.jsdelivr.net/npm/mathjax@4/tex-mml-chtml.js">
    </script>

</head>


<body class="blog-article">

    <main class="blog-post">
        {blog_nav(prefix)}


        <!-- ==========================
             Article Header
             ========================== -->

        <header class="post-header">
            {category_link}

            <h1>{html.escape(str(title))}</h1>

            {
                f'<p class="paper-authors">{html.escape(str(authors))}</p>'
                if authors
                else ""
            }

            {
                f'<p class="post-date">{html.escape(str(post_date))}</p>'
                if post_date
                else ""
            }

            {
                f'<p class="post-summary">{html.escape(str(summary))}</p>'
                if summary
                else ""
            }

        </header>


        {paper_info}


        <!-- ==========================
             Article
             ========================== -->

        <article class="post-content">
            {f'<nav class="article-toc" aria-label="Table of contents"><h2>Contents</h2>{toc}</nav>' if toc else ""}

            {article_html}

        </article>


        <!-- ==========================
             Navigation
             ========================== -->

        <nav class="post-navigation">

            <a href="{prefix}blog.html">
                ← Back to Blog
            </a>

        </nav>


    </main>

</body>

</html>
"""

    output_file = post_directory / "index.html"

    output_file.write_text(
        page,
        encoding="utf-8"
    )

    print(f"✓ Built post: {post_directory.name}")


# ============================================================
# Generate cards for blog.html
# ============================================================

def create_blog_card(post_directory):
    """
    Create the HTML card displayed on the main blog page.
    """

    post = load_post(post_directory)

    title = post.get("title", "Untitled Post")
    summary = post.get("summary", "")
    post_date = format_date(post.get("date", ""))

    folder_name = post_directory.relative_to(ROOT).as_posix()

    return f"""
        <article class="blog-card">

            <h2>
                <a href="{quote(folder_name)}/index.html">
                    {html.escape(str(title))}
                </a>
            </h2>

            <p class="blog-card-summary">
                {html.escape(str(summary))}
            </p>

            <p class="blog-card-date">
                {html.escape(str(post_date))}
            </p>

        </article>
    """


# ============================================================
# Build main blog page
# ============================================================

CATEGORY_DESCRIPTIONS = {
    "ai-ml": "Learning, deriving and implementing machine learning models.",
    "math": "Mathematical proofs, derivations and theoretical phenomena.",
    "computation": "Exploring the relationship between mathematics and computation.",
    "quantum": "Quantum theory, computation, information and machine learning.",
    "philosophy": "Reflections on intelligence, creativity, consciousness and life.",
    "papers": "Research papers, reconstructed proofs and reproduced experiments.",
}


def post_category(directory):
    if directory.parent.parent == BLOG_DIRECTORY:
        return directory.parent.name
    # Compatibility for articles not yet moved into category folders.
    value = load_post(directory).get("category")
    if not value and directory.name in {"jorge_mendez_paper", "junzhe_zhang_paper"}:
        return "papers"
    return str(value or "")


def blog_nav(prefix=""):
    return f'''<nav class="home-nav blog-nav" aria-label="Main navigation">
        <a href="{prefix}index.html">Main</a>
        <a href="{prefix}projects.html">Projects</a>
        <a href="{prefix}resume.pdf">Resume/CV</a>
        <a href="https://www.github.com/jssuedjr">GitHub</a>
        <a href="{prefix}blog.html" aria-current="page">Blog</a>
    </nav>'''


def listing_page(title, content, prefix=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(title)} | Jaime Sued</title>
    <link rel="stylesheet" href="{prefix}styles.css">
    <link rel="stylesheet" href="{prefix}blog.css">
</head>
<body class="blog-index">
    <main class="blog-content">
        {blog_nav(prefix)}
        {content}
    </main>
</body>
</html>'''


def article_list(directories, prefix="", show_category=True):
    from urllib.parse import quote
    items = []
    for directory in directories:
        post = load_post(directory)
        title = html.escape(str(post.get("title", "Untitled Post")))
        category = post_category(directory)
        label = BLOG_CATEGORIES.get(category, category or "Uncategorized")
        metadata = format_date(post.get("date", ""))
        if show_category:
            metadata = " · ".join(filter(None, [metadata, label]))
        summary = html.escape(str(post.get("summary", "")))
        url = f"{prefix}{quote(directory.relative_to(ROOT).as_posix())}/index.html"
        items.append(f'<li><a href="{url}">{title}</a><span>{html.escape(metadata)}</span>'
                     + (f'<p>{summary}</p>' if summary else '') + '</li>')
    return '<ul class="blog-article-list">' + "\n".join(items) + '</ul>' if items else '<p class="blog-empty">No articles published yet.</p>'


def build_blog_index(post_directories):
    cards = []
    category_root = ROOT / "blog-categories"
    category_root.mkdir(exist_ok=True)
    for key, label in BLOG_CATEGORIES.items():
        posts = [d for d in post_directories if post_category(d) == key]
        description = html.escape(CATEGORY_DESCRIPTIONS[key])
        count = f"{len(posts)} article" + ("" if len(posts) == 1 else "s")
        cards.append(f'''<a class="blog-category-card" href="blog-categories/{key}.html">
            <h2>{html.escape(label)}</h2><p>{description}</p><span>{count}</span></a>''')
        content = f'''<header class="blog-header">
            <a href="../blog.html">← All blog sections</a>
            <h1>{html.escape(label)}</h1><p>{description}</p></header>
            <section><h2>Articles</h2>{article_list(posts, "../", False)}</section>'''
        (category_root / f"{key}.html").write_text(listing_page(label, content, "../"), encoding="utf-8")
    other = [d for d in post_directories if post_category(d) not in BLOG_CATEGORIES]
    content = f'''<header class="blog-header"><h1>Blog &amp; Research Notes</h1>
        <p class="blog-tagline">Explorations in Mathematics, Intelligence, and Information</p>
        <p>A collection of my learning experiences, mathematical explorations, research interests, and questions about intelligence, computation, and reality.</p></header>
        <section class="blog-category-grid" aria-label="Blog sections">{"".join(cards)}</section>
        <section class="blog-recent"><h2>Recent Writing</h2>{article_list(post_directories[:5])}</section>
        <section class="blog-recent"><h2>All Articles</h2>{article_list(post_directories)}</section>'''
    BLOG_INDEX.write_text(listing_page("Blog & Research Notes", content), encoding="utf-8")
    print("✓ Built blog landing page and six category pages")


# ============================================================
# Build entire blog
# ============================================================


# Homepage recent writing (generated from the same sorted posts).
BLOG_CATEGORIES = {
    "ai-ml": "My Journey Through AI & ML",
    "math": "Mathematics & Theoretical ML",
    "computation": "Computation & Programming Languages",
    "quantum": "Quantum Mechanics, Information & AI",
    "philosophy": "Philosophy & Personal",
    "papers": "Paper Reviews & Reading Notes",
}


def build_recent_writing(post_directories, limit=5):
    from urllib.parse import quote

    homepage = ROOT / "index.html"
    start = "<!-- RECENT_WRITING_START -->"
    end = "<!-- RECENT_WRITING_END -->"
    source = homepage.read_text(encoding="utf-8")
    if source.count(start) != 1 or source.count(end) != 1:
        raise ValueError("Expected one pair of Recent Writing markers in index.html")
    before, _, tail = source.partition(start)
    _, separator, after = tail.partition(end)
    if not separator:
        raise ValueError("Recent Writing markers are out of order")

    items = []
    for directory in post_directories[:limit]:
        post = load_post(directory)
        title = html.escape(str(post.get("title", "Untitled Post")))
        category = post_category(directory)
        label = BLOG_CATEGORIES.get(str(category), str(category) or "Uncategorized")
        metadata = " · ".join(filter(None, [format_date(post.get("date", "")), label]))
        url = f"{quote(directory.relative_to(ROOT).as_posix())}/index.html"
        items.append(f'<li><a href="{url}">{title}</a><span>{html.escape(metadata)}</span></li>')

    content = ('<ul class="recent-posts">\n                ' + '\n                '.join(items) + '\n            </ul>') if items else '<p>No articles published yet.</p>'
    homepage.write_text(before + start + "\n            " + content + "\n            " + end + after, encoding="utf-8")
    print("✓ Updated homepage recent writing")


def build_blog():
    """
    Discover every blog directory containing post.md,
    build every article, and rebuild blog.html.
    """

    print("\nBuilding blog...\n")

    post_directories = []

    # --------------------------------------------------------
    # Discover posts
    # --------------------------------------------------------

    write_highlight_css(ROOT)
    BLOG_DIRECTORY.mkdir(exist_ok=True)
    for category in BLOG_CATEGORIES:
        category_directory = BLOG_DIRECTORY / category
        category_directory.mkdir(exist_ok=True)
        post_directories.extend(
            directory for directory in sorted(category_directory.iterdir())
            if directory.is_dir() and (directory / "post.md").is_file()
        )

    # Keep legacy flat posts visible during migration.
    post_directories.extend(
        directory for directory in sorted(BLOG_DIRECTORY.iterdir())
        if directory.is_dir() and directory.name not in BLOG_CATEGORIES
        and (directory / "post.md").is_file()
    )

    # --------------------------------------------------------
    # Sort newest -> oldest
    # --------------------------------------------------------

    def post_date(directory):

        post = load_post(directory)

        value = post.get("date")

        if isinstance(value, datetime):
            return value

        if isinstance(value, date):
            return datetime.combine(
                value,
                datetime.min.time()
            )

        try:
            return datetime.strptime(
                str(value),
                "%Y-%m-%d"
            )

        except (ValueError, TypeError):
            return datetime.min


    post_directories.sort(
        key=post_date,
        reverse=True
    )

    # --------------------------------------------------------
    # Build posts
    # --------------------------------------------------------

    for directory in post_directories:
        build_post(directory)

    # --------------------------------------------------------
    # Build blog homepage
    # --------------------------------------------------------

    build_blog_index(post_directories)
    build_recent_writing(post_directories)

    print(
        f"\nFinished! Built "
        f"{len(post_directories)} post(s).\n"
    )


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    build_blog()