"""Writes two parts of the Research page's figure to _includes/research-works.html.

The figure has three layers: the three questions (Definition, Representation, Computation) in one
frame, then the works, then Application.

The works are ONE graph of what builds on what, read from left to right: a column for each step, an
arrow from a work to each work that builds on it. Over a work's name stand the marks of the questions
it speaks to, in the shapes and colors the three cards wear (circle, diamond, square). Pressing a name shows, under the graph, what that
work adds to each of those questions and a link to it; a button shows this for every work at once.

Application is a set of pictures in two halves (reasoning and communication, embodied): one for each
task or environment the questions were tried on, its name under the picture, then what it is in a few
words, then the works that used it; pressing a work selects it in the graph of projects.

The page places the parts with {% include research-works.html card="works" %} and card="app"; the
script that opens the notes and draws the arrows is in _pages/research.md, the styles in
_sass/layout/_research.scss. The pictures are in assets/images/research/.

Then run, from the repository root:

    python3 _tools/research_works.py
"""
import html
import re
from pathlib import Path

# the three questions, in the order their dots and their lines appear
POINTS = [("def", "Definition"), ("rep", "Representation"), ("comp", "Computation")]

LINK = {
    "SHAPE": "/shape/",
    "COOP<sup>2</sup>": "https://arxiv.org/abs/2603.00349",
    "TEA": "/tea/",
    "iCORE": "https://arxiv.org/abs/2607.27429",
    "DIG to Heal": "https://arxiv.org/abs/2603.00309",
    "Five Ws": "https://openreview.net/forum?id=LGsed0QQVq",
    "DR. WELL": "https://arxiv.org/abs/2511.04646",
    "CUBE": "https://openreview.net/forum?id=T7OoS6t11c",
    "DAMCS": "https://arxiv.org/abs/2502.05453",
    "LLM Digital Twin": "https://arxiv.org/abs/2403.16809",
}

# The works, in the order they should be read (by year). Each is (name, place, place on a narrow
# figure, what it adds to each question it speaks to: one short clause starting with a verb, in plain text).
# A place is (column, line): columns count from
# 1, left to right, a later column building on an earlier one; a line is the height at which the name
# stands in its column, 0 for the top line, quarters allowed. On the wide figure every work stands to
# the right of what it builds on (six columns). A phone cannot hold six columns, so there iCORE
# stands under DIG to Heal and SHAPE over TEA (four columns).
WORKS = [
    ("Five Ws", (1, 1), (1, 1), {
        "def": "Surveys communication methods and structures in LLM multi-agent systems",
    }),
    ("DAMCS", (2, 0.5), (2, 0.5), {
        "def": "Designs tasks that require collaboration among multiple agents",
        "rep": "Organizes each agent's memory as a hierarchical knowledge graph, updated through structured communication",
    }),
    ("CUBE", (2, 1.5), (2, 1.5), {
        "def": "Designs tasks that require collaboration among multiple agents",
    }),
    ("DR. WELL", (3, 0), (3, 0), {
        "rep": "Organizes shared multi-agent experience in a layered graph of different levels of abstraction",
        "comp": "Aggregates success over the graph at each level of abstraction, for reuse",
    }),
    ("DIG to Heal", (3, 2.25), (3, 2.25), {
        "def": "Frames collaboration as sharing messages and work: what agents share now shapes what each can access later",
        "rep": "Models interaction as a network of information events passing among agent activations",
        "comp": "Defines failures on the interaction structure, then detects and heals them as they arise",
    }),
    ("COOP<sup>2</sup>", (3, 1), (3, 1), {
        "def": "Formalizes cooperative tasks as constraint-guarded state transitions that agents must jointly satisfy",
        "rep": "Connects agents' symbolic activity (plans, messages, interruptions) to grounded actions and task progress",
        "comp": "Diagnoses where and why cooperation breaks down, then repairs predicted constraint failures",
    }),
    ("iCORE", (4, 3.25), (3, 3.75), {
        "rep": "Links a cooperation graph of interactions to an obligation graph of work and assignments through an audit map",
        "comp": "Formalizes work soundness and assignment stability, with local-to-global guarantees and a performance bound",
    }),
    ("TEA", (5, 2), (4, 2), {
        "def": "Unifies interdependence by connecting environment changes to agent interactions",
        "rep": "Couples an agent interaction graph with an agent-built task graph, both grounded in the shared environment",
        "comp": "Recovers a collaboration policy from a trace, then improves it against task progress and outcomes",
    }),
    ("SHAPE", (6, 0.5), (4, 0.25), {
        "def": "Characterizes what a task demands of a team: parallel participation and heterogeneous participation",
    }),
]

# (earlier work, later work) for each arrow. Add "bend" as a third item for an arrow that has to pass a
# column: it leaves the earlier work downwards and runs along the later work's line.
BUILDS = [
    ("Five Ws", "DAMCS"), ("Five Ws", "CUBE"), ("Five Ws", "DIG to Heal", "bend"),
    ("DAMCS", "DR. WELL"), ("DAMCS", "COOP<sup>2</sup>"), ("CUBE", "COOP<sup>2</sup>"),
    ("DIG to Heal", "iCORE"),
    ("COOP<sup>2</sup>", "TEA"), ("DIG to Heal", "TEA"), ("iCORE", "TEA"),
    ("COOP<sup>2</sup>", "SHAPE"), ("TEA", "SHAPE"),
]

# On the narrow figure these two pairs share a column, so their arrow runs straight up or down.
NARROW = {("DIG to Heal", "iCORE"): "vertical", ("TEA", "SHAPE"): "vertical"}

# Tasks and environments built by others; every other tile was built by us. A tile's name is
# highlighted when it is ours and outlined when it is not, and a line under the tiles says so
# ("built by us" / "built by others").
EXISTING = {"Silo-Bench", "BEHAVIOR"}

# The Application card, in two halves that stand side by side with a line between them: the half's
# name, then its tasks or environments, the most recent first, each as (name, what it is in a few
# words, picture in assets/images/research/, what the picture shows, the works that used it, the
# most recent first). Two
# stand on a line in a half, so four make two lines.
APPS = [
    ("Reasoning and communication", [
        ("Collaborative coding", "collectively refactor a redundant code base", "application-coding.svg",
         "A code base of four files over a pool of six agents; five work on a file each, two of them on the same file",
         ["TEA"]),
        ("Silo-Bench", "communication among agents holding partial information", "application-silo-bench.svg",
         "A list of nine numbers split among three agents, each closed in with its own three; the question is about the whole list",
         ["TEA"]),
        ("Fully parallelizable tasks", "independent parts, processed at once, then merged", "application-parallel-tasks.svg",
         "A long list cut into four equal parts, one agent working on each part at the same time, and their counts merged into one chart",
         ["iCORE", "DIG to Heal"]),
        ("Tasks with dependencies", "dependent parts, processed in stages, then merged", "application-dependent-tasks.svg",
         "Six steps in three stages, an agent on each: three first steps, two that each merge two of them, and a last one that merges those two",
         ["iCORE", "DIG to Heal"]),
    ]),
    ("Embodied", [
        ("BEHAVIOR", "3D household tasks", "application-behavior.jpg",
         "Two mobile robots, one with an arm, moving a box across a simulated living room", ["SHAPE"]),
        ("MA-Crafter", "2D resource collection and tool crafting game", "application-ma-crafter.jpg",
         "Six agents' views of one Crafter world: grass, stone, lava, and each agent's inventory",
         ["COOP<sup>2</sup>", "DAMCS"]),
        ("CUBE", "2D collective block pushing", "application-cube.jpg",
         "A grid with five agents, boxes of different sizes and a goal zone along one edge",
         ["COOP<sup>2</sup>", "DR. WELL", "CUBE"]),
        ("Digital twin", "temperature control in a simulated shopping mall", "application-digital-twin.png",
         "An LLM-based digital twin of a building's occupants feeding their preferences to an air-conditioning controller",
         ["LLM Digital Twin"]),
    ]),
]


def plain(name):
    """The name without markup: COOP<sup>2</sup> is COOP2."""
    return re.sub(r"<[^>]+>", "", name)


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", plain(name).lower()).strip("-")


def link(name):
    """The link in a note's head. It reads "Link" for every work, whether it goes to the work's own
    page on this site or to its paper; the label read out by a screen reader says which."""
    href = LINK[name]
    what = "project page" if href.startswith("/") else "paper"
    return '<a href="%s" aria-label="Link to the %s %s">Link</a>' % (href, html.escape(plain(name)), what)


def dot(point):
    return '<span class="rt-dot rt-%s"></span>' % point


def works():
    ident = {name: slug(name) for name, _, _, _ in WORKS}
    sign = {"bend": "~", "vertical": "^"}
    wide, narrow = [], []
    for build in BUILDS:
        kind = build[2] if len(build) > 2 else ""
        wide.append(ident[build[0]] + sign.get(kind, ">") + ident[build[1]])
        narrow.append(ident[build[0]] + sign.get(NARROW.get((build[0], build[1]), kind), ">") + ident[build[1]])
    out = ['<div class="research-cycle-works">',
           '  <div class="rc-names rc-graph" role="group" aria-label="Projects, from left to right in the order they build on one another" '
           'data-edges="%s" data-edges-narrow="%s">' % (" ".join(wide), " ".join(narrow)),
           '    <svg class="rc-edges" aria-hidden="true"><path/></svg>']
    row = lambda line: int(round(line * 4)) + 1
    for name, place, small, adds in WORKS:
        mine = [(point, title) for point, title in POINTS if point in adds]
        speaks = "speaks to " + ", ".join(title.lower() for _, title in mine)
        out.append('    <button type="button" class="rc-work" data-node="%s" style="--c: %d; --r: %d; --cn: %d; --rn: %d" '
                   'aria-expanded="false" aria-controls="rc-work-%s" aria-label="%s, %s">'
                   '<span class="rc-dots" aria-hidden="true">%s</span><span class="rc-name">%s</span></button>'
                   % (ident[name], place[0], row(place[1]), small[0], row(small[1]), ident[name], html.escape(plain(name)), speaks,
                      "".join(dot(point) for point, _ in mine), name))
    out.append('  </div>')
    out.append('  <div class="rc-notes">')
    for name, place, small, adds in WORKS:
        out.append('    <div class="rc-note" id="rc-work-%s" hidden>' % ident[name])
        out.append('      <p class="rc-note-head"><span class="rc-note-name">%s</span>%s</p>' % (name, link(name)))
        out.append('      <dl class="rc-points">')
        for point, title in POINTS:
            if point in adds:
                out.append('        <dt>%s%s</dt><dd>%s</dd>' % (dot(point), title, html.escape(adds[point])))
        out.append('      </dl>')
        out.append('    </div>')
    out.append('  </div>')
    out.append('</div>')
    return out


def used(name):
    """A work under a tile. A work that stands in the graph of projects is a button that selects it
    there, exactly as its name in the graph does (the page's script also brings the graph into view),
    so the tiles do not send the reader off the page. A work that is not in the graph has nowhere to
    point on the page and keeps the link to its paper."""
    if name in {work[0] for work in WORKS}:
        return ('<button type="button" class="rc-app-work" data-work="%s" aria-controls="rc-work-%s">%s</button>'
                % (slug(name), slug(name), name))
    return '<a href="%s">%s</a>' % (LINK[name], name)


def applications():
    out = ['<div class="research-cycle-apps">']
    for k, (half, tiles) in enumerate(APPS):
        if k:
            out.append('  <span class="rc-app-rule" aria-hidden="true"></span>')
        out.append('  <ul class="rc-app-group" aria-label="%s">' % half)
        for name, about, picture, shows, works in tiles:
            out.append('    <li>')
            out.append('      <img src="/assets/images/research/%s" alt="%s" loading="lazy">' % (picture, html.escape(shows)))
            kind = ("existing", "built by others") if name in EXISTING else ("ours", "built by us")
            out.append('      <span class="rc-app-name rc-app-name--%s">%s<span class="screen-reader-text">, %s</span></span>' % (kind[0], name, kind[1]))
            out.append('      <span class="rc-app-about">%s</span>' % html.escape(about))
            out.append('      <span class="rc-app-works">%s</span>' % ", ".join(used(w) for w in works))
            out.append('    </li>')
        out.append('  </ul>')
    out.append('</div>')
    out.append('<p class="rc-app-legend"><span class="rc-app-key rc-app-name--ours" aria-hidden="true"></span>built by us'
               '<span class="rc-app-key rc-app-name--existing" aria-hidden="true"></span>built by others</p>')
    return out


def build():
    out = ['{% if include.card == "works" %}']
    out += works()
    out.append('{% endif %}')
    out.append('{% if include.card == "app" %}')
    out += applications()
    out.append('{% endif %}')
    return "\n".join(out) + "\n"


def main():
    target = Path(__file__).resolve().parent.parent / "_includes" / "research-works.html"
    target.write_text(build(), encoding="utf-8")
    print("wrote", target)


if __name__ == "__main__":
    main()
