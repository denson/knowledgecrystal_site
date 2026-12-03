"""Generate Markdown from the public pages rendered by Jekyll."""

from pathlib import Path
import sys
from urllib.parse import urljoin
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup
from markdownify import markdownify


def convert_page(html):
    soup = BeautifulSoup(html.read_text(encoding="utf-8"), "html.parser")
    alternate = soup.select_one('link[rel="alternate"][type="text/markdown"]')
    if alternate is None:
        return None

    canonical = soup.select_one('link[rel="canonical"]')["href"]
    target = html.with_suffix(".md")
    url = urljoin(canonical, target.name)
    if alternate["href"] != url:
        raise ValueError(f"Markdown link on {canonical} must point to {url}")

    body = soup.main
    for tag in body.select("style, script, .post-nav, .back-to-blog"):
        tag.decompose()
    for tag in body.select("a[href], img[src]"):
        attribute = "href" if tag.name == "a" else "src"
        tag[attribute] = urljoin(canonical, tag[attribute])

    content = markdownify(str(body), heading_style="ATX", bullets="-").strip()
    title = soup.title.get_text(strip=True).removesuffix(" - Knowledge Crystal")
    text = f"{content}\n\n[Original page]({canonical})\n"
    target.write_text(text, encoding="utf-8")
    return title, canonical, url, text


def write_markdown_site(site):
    landing = ["index.html", "about.html", "projects.html", "blog.html"]
    groups = {"Pages": [], "Articles": [], "Project guides and references": []}
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    full_text = []
    home = None
    paths = sorted(site.rglob("*.html"))
    paths.sort(key=lambda p: landing.index(p.name) if p.parent == site and p.name in landing else len(landing))

    for html in paths:
        page = convert_page(html)
        if page is None:
            continue
        title, canonical, url, text = page
        path = html.relative_to(site)
        if path == Path("index.html"):
            home = canonical
        if len(path.parts) == 1:
            group = "Pages"
        elif path.parts[0] == "blog":
            group = "Articles"
        else:
            group = "Project guides and references"
        groups[group].append(f"- [{title}]({url})")
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = canonical
        full_text.append(text.rstrip())

    if home is None:
        raise ValueError("Missing homepage Markdown")
    index = ["# Knowledge Crystal", "",
             "> Denson Smith’s public portfolio, articles, and project guides.", "",
             f"[Full site in one Markdown file]({urljoin(home, 'llms-full.txt')})"]
    for group, entries in groups.items():
        if entries:
            index.extend(["", f"## {group}", "", *entries])
    (site / "llms.txt").write_text("\n".join(index) + "\n", encoding="utf-8")
    (site / "llms-full.txt").write_text("\n\n---\n\n".join(full_text) + "\n", encoding="utf-8")
    ET.ElementTree(sitemap).write(site / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    print(f"Generated Markdown for {len(full_text)} pages")


if __name__ == "__main__":
    write_markdown_site(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("_site"))
