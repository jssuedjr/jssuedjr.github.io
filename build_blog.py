from pathlib import Path
from datetime import date, datetime
import html
from urllib.parse import quote

import frontmatter
import markdown
from site_templates import render_page, render_template, sync_home_navigation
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
    if post.get("toc", True) is False:
        toc = ""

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

    page = render_page("article.html", title=title, prefix=prefix, active="blog",
        body_class="blog-article", main_class="blog-post", nav_class="blog-nav",
        category_link=category_link, authors=authors, post_date=post_date,
        summary=summary, paper_info=paper_info, toc=toc, article_html=article_html)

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
    "ai-ml": "",
    "math": "",
    "computation": "",
    "quantum": "",
    "philosophy": "",
    "papers": "",
}


def post_category(directory):
    if directory.parent.parent == BLOG_DIRECTORY:
        return directory.parent.name
    # Compatibility for articles not yet moved into category folders.
    value = load_post(directory).get("category")
    if not value and directory.name in {"jorge_mendez_paper", "junzhe_zhang_paper"}:
        return "papers"
    return str(value or "")


def article_items(directories, prefix="", show_category=True):
    items = []
    for directory in directories:
        post = load_post(directory)
        category = post_category(directory)
        label = BLOG_CATEGORIES.get(category, category or "Uncategorized")
        metadata = format_date(post.get("date", ""))
        if show_category:
            metadata = " · ".join(filter(None, [metadata, label]))
        items.append(dict(title=post.get("title", "Untitled Post"), metadata=metadata,
            summary=post.get("summary", ""),
            url=f"{prefix}{quote(directory.relative_to(ROOT).as_posix())}/index.html"))
    return items


def article_list(directories, prefix="", show_category=True):
    return render_template("article_list.html", items=article_items(directories, prefix, show_category))


def build_blog_index(post_directories):
    categories = []
    category_root = ROOT / "blog-categories"
    category_root.mkdir(exist_ok=True)
    layout = dict(active="blog", body_class="blog-index", main_class="blog-content", nav_class="blog-nav")
    for key, label in BLOG_CATEGORIES.items():
        posts = [d for d in post_directories if post_category(d) == key]
        description = CATEGORY_DESCRIPTIONS[key]
        categories.append(dict(key=key, label=label, description=description, count=len(posts)))
        page = render_page("category.html", title=label, prefix="../", description=description,
                           articles=article_list(posts, "../", False), **layout)
        (category_root / f"{key}.html").write_text(page, encoding="utf-8")
    page = render_page("blog.html", title="Blog & Research Notes", categories=categories,
                       recent=article_list(post_directories[:5]), articles=article_list(post_directories), **layout)
    BLOG_INDEX.write_text(page, encoding="utf-8")
    print("✓ Built blog landing page and six category pages")


# ============================================================
# Build entire blog
# ============================================================


# Homepage recent writing (generated from the same sorted posts).
BLOG_CATEGORIES = {
    "ai-ml": "Learning AI & ML",
    "math": "Mathematics & ML",
    "computation": "Computation & Programming Languages",
    "quantum": "Learning Quantum Information Theory",
    "philosophy": "Philosophy & Personal",
    "papers": "Papers I Like",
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

    content = render_template("recent_writing.html", items=article_items(post_directories[:limit]))
    homepage.write_text(before + start + "\n            " + content + "\n            " + end + after, encoding="utf-8")
    sync_home_navigation(homepage)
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
    # Exclude unpublished drafts
    # --------------------------------------------------------

    published_posts = []

    for directory in post_directories:
        post = load_post(directory)

        if post.get("draft", False) is True:
            # Remove previously generated article HTML.
            output_file = directory / "index.html"
            output_file.unlink(missing_ok=True)

            print(f"Skipped draft: {directory.name}")
            continue

        published_posts.append(directory)

    post_directories = published_posts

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