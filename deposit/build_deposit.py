#!/usr/bin/env python3
"""Build the Zenodo deposit of Sensing Sound and Music: three versions, one concept record.

This file is the only place the facts live. Running it writes, for each edition, a folder with
`.zenodo.json` (the metadata, with the description generated from the facts below), `README.md`,
the source archive made with `git archive` (not committed) and `SHA256SUMS.txt`; and, once, the
deposit-level `README.md` and the repository's `CITATION.cff`. Standard library only.

    .venv/bin/python build_deposit.py            # everything
    .venv/bin/python build_deposit.py --check    # fail if a written file differs from a rebuild

Nothing is uploaded. `upload_drafts.py` does that, with Alexander's token.
"""
import hashlib, html, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
GITHUB = "https://github.com/fourMs/sensingsoundandmusic"
ONLINE = "https://fourms.github.io/sensingsoundandmusic/"
PUBLISHER = "fourMs Lab, University of Oslo"
TITLE = "Sensing Sound and Music"
SUBTITLE = "An open textbook on music psychology and music technology"

# Names as the people's own ORCID profiles spell them. Anna-Maria Christodoulou has no ORCID that
# could be confirmed; she is listed without one (question in HANDOVER.md).
PEOPLE = {
    "jensenius": dict(name="Jensenius, Alexander Refsum", orcid="0000-0001-6171-8743", affiliation="University of Oslo",
                      family="Jensenius", given="Alexander Refsum"),
    "camara": dict(name="Schmidt Câmara, Guilherme", orcid="0000-0003-1041-7048", family="Schmidt Câmara", given="Guilherme"),
    "damario": dict(name="D'Amario, Sara", orcid="0000-0002-5976-0624", family="D'Amario", given="Sara"),
    "bishop": dict(name="Bishop, Laura", orcid="0000-0002-0656-3969", family="Bishop", given="Laura"),
    "serdar": dict(name="Serdar, Bilge", orcid="0000-0001-8580-5964", family="Serdar", given="Bilge"),
    "guo": dict(name="Guo, Jinyue", orcid="0009-0003-7438-1483", family="Guo", given="Jinyue"),
    "christodoulou": dict(name="Christodoulou, Anna-Maria", family="Christodoulou", given="Anna-Maria"),
}

# One entry per edition, in upload order. `date` is the date of the tagged commit. `credits` is the
# Credits line of the README at that tag. `ai` is true where that README names AI support.
EDITIONS = [
    dict(tag="v1.0.3", version="1.0.3", edition="1.0, autumn 2025 edition", date="2025-12-23", taught="autumn 2025",
         people=["jensenius", "camara", "damario", "bishop"], ai=False,
         licence_file="GNU General Public License, version 2, which was the licence file of the repository at that tag"),
    dict(tag="v2.0.0", version="2.0.0", edition="2.0, autumn 2026 edition", date="2026-08-12", taught="autumn 2026",
         people=["jensenius", "camara", "damario", "bishop", "serdar"], ai=True,
         licence_file="GNU General Public License, version 2, which was the licence file of the repository at that tag"),
    dict(tag="v2.1.0", version="2.1.0", edition="2.1, autumn 2026 edition before the exam", date="2026-11-18", taught="autumn 2026",
         people=["jensenius", "camara", "damario", "bishop", "serdar", "guo", "christodoulou"], ai=True, latest=True,
         licence_file=None),
]
KEYWORDS = ["music psychology", "music technology", "sound", "music", "psychoacoustics", "sound perception",
            "embodied music cognition", "machine listening", "open textbook", "open educational resource",
            "Jupyter Book", "MUS2640"]


def git(*args, binary=False):
    out = subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True).stdout
    return out if binary else out.decode("utf-8")


def chapters(tag):
    """Chapter titles from the book's table of contents at the tag, read from each file's frontmatter
    title or first heading, so the list cannot drift from the source."""
    toc = git("show", f"{tag}:book/myst.yml")
    files = re.findall(r"^\s*-\s*file:\s*(\S+)", toc, flags=re.M)
    titles = []
    for f in files:
        raw = git("show", f"{tag}:book/{f}")
        if f.endswith(".ipynb"):
            cells = json.loads(raw)["cells"]
            raw = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "markdown")
        m = re.search(r"^title:\s*[\"']?(.+?)[\"']?\s*$", raw, flags=re.M) or re.search(r"^#\s+(.+)$", raw, flags=re.M)
        t = re.sub(r"^\d+\.\s*", "", m.group(1)).strip() if m else Path(f).stem
        titles.append("Introduction" if t == TITLE else t)
    return titles


def citation(e):
    names = [PEOPLE[p] for p in e["people"]]
    initials = lambda g: " ".join(w[0] + "." for w in re.split(r"[ -]", g))
    authors = ", ".join(f"{n['family']}, {initials(n['given'])}" for n in names)
    return (f"{authors} ({e['date'][:4]}). {TITLE}, version {e['version']}. {PUBLISHER}. "
            f"{GITHUB}/releases/tag/{e['tag']}")


def facts(e):
    chs = chapters(e["tag"])
    licence_note = (f"The text, figures and audio are licensed under Creative Commons Attribution 4.0 International. "
                    + ("The code, that is the web apps in the book folder, the notebook cells and the scripts, is licensed under the "
                       "GNU General Public License, version 3 or later, and its file is LICENSE-CODE in the archive. "
                       if e["tag"] == "v2.1.0" else
                       f"The file LICENSE in the archive is the {e['licence_file']}; the book's own declaration in book/myst.yml, "
                       "which governs the text, figures and audio, is Creative Commons Attribution 4.0 International. "
                       "The code carries no separate licence statement at that tag. ")
                    + "Audio recordings and other material by third parties keep their own licences, stated where they are used.")
    para = {
        "open": (f"{TITLE} is an open textbook that introduces music students to basic concepts in music psychology and music "
                 f"technology and bridges these two often separated literatures. This record holds the source of edition {e['edition']}, "
                 f"the lecture notes of the course MUS2640 at the University of Oslo as taught in {e['taught']}. "
                 "The book is written in Jupyter Book (MyST) and combines text, inline code, figures and interactive examples."),
        "contents": ("The archive holds the whole repository at the tagged commit: the chapters as notebooks and Markdown files, "
                     "their figures and audio examples, the web apps, the scripts and the requirements file. "
                     "No PDF is included, since the book is published as a website and not as a printed document."),
        "use": ("Unpack the archive, install the packages in requirements.txt in a virtual environment, and follow the build steps in "
                "README.md in the archive to read the book locally."),
        "ai": ("AI support is credited in the repository: Claude, Cursor, CoPilot, NotebookLM and Gemini." if e["ai"] else None),
        "later": ("Other editions are listed as the versions of this record. "
                  + (f"The online book at {ONLINE} shows the current state of the book, which may be later than this edition."
                     if e.get("latest") else "")).strip(),
    }
    return chs, para, licence_note


def description_html(e):
    chs, para, licence_note = facts(e)
    names = "; ".join(f"{PEOPLE[p]['name']}" + (f" (ORCID {PEOPLE[p]['orcid']})" if PEOPLE[p].get("orcid") else "") for p in e["people"])
    p = lambda s: f"<p>{html.escape(s, quote=False)}</p>"
    out = [p(para["open"]),
           p(f"Creators: {names}"),
           p(f"Publisher: {PUBLISHER}"),
           p(f"Taught: {e['taught']}, MUS2640, Department of Musicology, University of Oslo"),
           p("Licence: CC BY 4.0"),
           "<p><strong>Contents</strong></p>", p(para["contents"]),
           "<p>The chapters of this edition, in order:</p>",
           "<ul>" + "".join(f"<li>{html.escape(c, quote=False)}</li>" for c in chs) + "</ul>",
           "<p><strong>Using the record</strong></p>", p(para["use"])]
    if para["ai"]:
        out.append(p(para["ai"]))
    out += ["<p><strong>Citation</strong></p>", p(citation(e)),
            "<p><strong>Licence</strong></p>", p(licence_note), p(para["later"])]
    return "\n".join(out)


def zenodo_json(e):
    rel = [dict(relation="isSupplementTo", identifier=f"{GITHUB}/releases/tag/{e['tag']}", scheme="url", resource_type="software")]
    if e.get("latest"):
        rel.append(dict(relation="isVariantFormOf", identifier=ONLINE, scheme="url", resource_type="publication-book"))
    creators = []
    for p in e["people"]:
        c = {"name": PEOPLE[p]["name"]}
        if PEOPLE[p].get("orcid"):
            c["orcid"] = PEOPLE[p]["orcid"]
        if PEOPLE[p].get("affiliation"):
            c["affiliation"] = PEOPLE[p]["affiliation"]
        creators.append(c)
    return {"upload_type": "publication", "publication_type": "book", "title": TITLE, "version": e["version"],
            "publication_date": e["date"], "creators": creators, "description": description_html(e),
            "access_right": "open", "license": "cc-by-4.0", "language": "eng", "keywords": KEYWORDS,
            "imprint_publisher": PUBLISHER, "related_identifiers": rel}


def readme(e, z):
    """README.md from the .zenodo.json, so the two cannot disagree. Plain text, no tables."""
    chs, para, licence_note = facts(e)
    lines = [f"# {TITLE}, edition {e['edition']}", "", para["open"], "",
             "Creators: " + "; ".join(f"{c['name']}" + (f" (ORCID {c['orcid']})" if c.get("orcid") else "") for c in z["creators"]),
             f"Publisher: {z['imprint_publisher']}",
             f"Taught: {e['taught']}, MUS2640, Department of Musicology, University of Oslo",
             "Licence: CC BY 4.0", "", "## 1. Contents", "", para["contents"], "", "Chapters, in order:", ""]
    lines += [f"- {c}" for c in chs]
    lines += ["", "## 2. Using the record", "", para["use"], ""]
    if para["ai"]:
        lines += [para["ai"], ""]
    lines += ["## 3. Citation", "", citation(e), "", "## 4. Licence", "", licence_note, "", para["later"], ""]
    return "\n".join(lines)


def deposit_readme():
    rows = [f"- {e['version']}: edition {e['edition']}, tagged commit of {e['date']}." for e in EDITIONS]
    return "\n".join([
        f"# {TITLE}: Zenodo deposit", "",
        f"This folder prepares the deposit of the open textbook {TITLE} as one Zenodo concept record with three versions.", "",
        f"Creators: Alexander Refsum Jensenius (ORCID 0000-0001-6171-8743) and the co-teachers credited in each edition",
        f"Publisher: {PUBLISHER}", "Licence: CC BY 4.0 for text, figures and audio; GPL-3.0-or-later for code", "",
        "## 1. Versions, in upload order", "", *rows, "",
        "## 2. Files per version", "",
        "Each folder named after a tag holds .zenodo.json (the metadata), README.md (uploaded with the archive), SHA256SUMS.txt "
        "and the source archive made with git archive. The archives are not tracked in git.", "",
        "## 3. Rebuild and upload", "",
        "build_deposit.py regenerates every file from the facts it holds. upload_drafts.py creates drafts only and never publishes; "
        "its default is a dry run. See HANDOVER.md for the commands.", ""])


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def cff():
    e = EDITIONS[-1]
    auth = []
    for p in e["people"]:
        n = PEOPLE[p]
        s = f'  - family-names: "{n["family"]}"\n    given-names: "{n["given"]}"'
        if n.get("orcid"):
            s += f'\n    orcid: "https://orcid.org/{n["orcid"]}"'
        if n.get("affiliation"):
            s += f'\n    affiliation: "{n["affiliation"]}"'
        auth.append(s)
    return "\n".join([
        "cff-version: 1.2.0", 'message: "If you use this book, please cite it as below."',
        f'title: "{TITLE}"', f'abstract: "{SUBTITLE}; lecture notes for the course MUS2640 at the University of Oslo."',
        "type: book", "authors:", *auth,
        f'version: "{e["version"]}"', f'date-released: "{e["date"]}"',
        'license: "CC-BY-4.0"', f'repository-code: "{GITHUB}"', f'url: "{ONLINE}"',
        "# doi: add the concept DOI of the Zenodo record here once it exists",
        "keywords:", *[f'  - "{k}"' for k in KEYWORDS], ""])


def main():
    check = "--check" in sys.argv
    outputs = {HERE / "README.md": deposit_readme(), REPO / "CITATION.cff": cff()}
    for e in EDITIONS:
        d = HERE / e["tag"]
        z = zenodo_json(e)
        outputs[d / ".zenodo.json"] = json.dumps(z, ensure_ascii=False, indent=2) + "\n"
        outputs[d / "README.md"] = readme(e, z)
    bad = 0
    for path, text in outputs.items():
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                print("DIFFERS", path); bad += 1
        else:
            path.parent.mkdir(exist_ok=True); path.write_text(text, encoding="utf-8")
    if check:
        sys.exit(1 if bad else 0)
    for e in EDITIONS:
        d = HERE / e["tag"]
        zp = d / f"sensingsoundandmusic-{e['tag']}-source.zip"
        data = git("archive", "--format=zip", f"--prefix=sensingsoundandmusic-{e['tag']}/", e["tag"], binary=True)
        if not data:
            sys.exit(f"empty archive for {e['tag']}")
        zp.write_bytes(data)
        sums = "".join(f"{sha256(f)}  {f.name}\n" for f in (zp, d / "README.md"))
        (d / "SHA256SUMS.txt").write_text(sums, encoding="utf-8")
        print(f"{e['tag']}: {zp.name} {zp.stat().st_size / 1e6:.1f} MB; {len(json.loads((d / '.zenodo.json').read_text())['creators'])} creators")


if __name__ == "__main__":
    main()
