---
layout: archive
title: "Collaboration among intelligent entities"
permalink: /research/
author_profile: true
hide_archive_title: true
excerpt: "Definition, representation, and computation of collaboration among intelligent entities."
---

<div class="research-page">
  <h1 class="research-program-title">Collaboration among intelligent entities</h1>
  <section class="research-intro">
    <p class="research-summary"><strong>Collaboration unfolds over time</strong> as intelligent entities (e.g., LLM agents) <em>interact</em> with one another, <em>organize</em> and <em>revise</em> tasks, and <em>act</em> on a shared environment. Each agent’s actions can change what others know, what they can do, and what work remains. A <strong>collaboration policy</strong> may specify roles, interaction patterns, and coordination rules in advance, <em>or</em> leave some or all collaborative decisions to the agents, allowing collaboration to <em>emerge</em> as they work together.</p>
  </section>

  {% include research-fun.html %}

  <section class="research-section research-directions" aria-labelledby="directions-heading">
    <h2 id="directions-heading" class="research-divider">Research Interests</h2>
    <p class="research-summary research-interests-lead">My research aims to understand, represent, and improve this evolving process, with a particular focus on collaboration that emerges from agents’ decisions (i.e., <strong>emergent or self-organized collaboration</strong>). The following three questions guide my work and its applications.</p>

    <figure class="research-cycle" aria-label="Three layers. Definition, representation, and computation form a triangle inside one frame, each with its question. Under them, the projects as one graph of what builds on what; a mark over a project (a circle for definition, a diamond for representation, a square for computation) shows each question it speaks to, and selecting a project shows what it adds to each. Under the projects, the applications.">
      <div class="research-cycle-diagram">
        <div class="research-cycle-bubble" aria-hidden="true"></div>
        <div class="research-cycle-node research-cycle-node--definition">
          <h3><span class="rt-dot rt-def" aria-hidden="true"></span>Definition</h3>
          <p class="research-cycle-theme"><span>Interdependence</span> <span>collective capability</span></p>
          <p class="research-cycle-question">What primitives constitute collaboration among intelligent entities?</p>
        </div>
        <div class="research-cycle-sides" aria-hidden="true">
          <span class="research-cycle-edge research-cycle-edge--left"></span>
          <span class="research-cycle-edge research-cycle-edge--right"></span>
        </div>
        <div class="research-cycle-node research-cycle-node--representation">
          <h3><span class="rt-dot rt-rep" aria-hidden="true"></span>Representation</h3>
          <p class="research-cycle-theme"><span>Expressiveness</span> <span>generalizability</span> <span>scalability</span></p>
          <p class="research-cycle-question">What structure can represent collaboration, whether predefined or emergent?</p>
        </div>
        <span class="research-cycle-edge research-cycle-edge--base" aria-hidden="true"></span>
        <div class="research-cycle-node research-cycle-node--computation">
          <h3><span class="rt-dot rt-comp" aria-hidden="true"></span>Computation</h3>
          <p class="research-cycle-theme"><span>Formal properties</span> <span>evaluation</span> <span>optimization</span></p>
          <p class="research-cycle-question">What can be derived, evaluated, and optimized, at what cost, and what else?</p>
        </div>
        <span class="research-cycle-edge research-cycle-edge--down" aria-hidden="true"></span>
        <div class="research-cycle-node research-cycle-node--works">
          <h3>Projects</h3>
          <button type="button" class="rc-all" aria-expanded="false">Expand all</button>
          {% include research-works.html card="works" %}
        </div>
        <span class="research-cycle-edge research-cycle-edge--down research-cycle-edge--down2" aria-hidden="true"></span>
        <div class="research-cycle-node research-cycle-node--application">
          <h3>Application</h3>
          <p class="research-cycle-theme"><span>Reasoning and communication</span> <span>embodied</span></p>
          <p class="research-cycle-question">What tasks can benefit from <span style="white-space: nowrap">multi-agent</span> collaboration, under what conditions, and to what degree?</p>
          {% include research-works.html card="app" %}
        </div>
        <div class="research-cycle-around" aria-hidden="true"><span class="rc-bend"></span><span class="rc-bend rc-bend--inner"></span><svg class="rc-tip rc-tip--top" viewBox="-8 -8 16 16"><path d="M5 -4.6 L0 0 L5 4.6"/></svg><svg class="rc-tip rc-tip--foot" viewBox="-8 -8 16 16"><path d="M5 -4.6 L0 0 L5 4.6"/></svg></div>
      </div>
    </figure>

    <script>
    (function () {
      var figure = document.querySelector('.research-cycle');
      if (!figure) { return; }
      var box = figure.querySelector('.research-cycle-works');
      var allButton = figure.querySelector('.rc-all');
      if (!box) { return; }

      function set(name, open) {
        name.setAttribute('aria-expanded', open ? 'true' : 'false');
        document.getElementById(name.getAttribute('aria-controls')).hidden = !open;
      }

      function setAll(open) {
        var names = box.querySelectorAll('.rc-work');
        for (var i = 0; i < names.length; i++) { set(names[i], open); }
        box.classList.toggle('is-all', open);
        if (allButton) {
          allButton.setAttribute('aria-expanded', open ? 'true' : 'false');
          allButton.textContent = open ? 'Collapse all' : 'Expand all';
        }
      }

      /* a work's name opens its note under the graph, alone; pressing it again closes it; the button opens or closes every note at once */
      figure.addEventListener('click', function (event) {
        if (!event.target.closest) { return; }
        if (event.target.closest('.rc-all')) {
          setAll(allButton.getAttribute('aria-expanded') !== 'true');
          return;
        }
        /* a work under an application tile selects that project in the graph above and brings the graph into view; pressed again, it closes it */
        var used = event.target.closest('.rc-app-work');
        if (used) {
          var project = box.querySelector('.rc-work[data-node="' + used.getAttribute('data-work') + '"]');
          if (!project) { return; }
          /* pressing it again, while that project is the one open, closes it, as pressing its name in the graph does */
          var open = project.getAttribute('aria-expanded') === 'true' && !box.classList.contains('is-all');
          var held = used.getBoundingClientRect().top;
          setAll(false);
          if (open) {
            /* the note that closed stood above the tile: keep the pressed name where it was in the window */
            var moved = used.getBoundingClientRect().top - held;
            if (moved) { window.scrollBy(0, moved); }
            return;
          }
          set(project, true);
          if (project.focus) { project.focus({ preventScroll: true }); }
          /* The jump is immediate, not animated: the note that opens (and the one that closes) changes the height of what
             lies above the tile, the browser shifts the page to hold the tile still, and an animated scroll started in the
             same moment can be dropped or land short. */
          figure.querySelector('.research-cycle-node--works').scrollIntoView({ block: 'start' });
          return;
        }
        var pressed = event.target.closest('.rc-work');
        if (!pressed) { return; }
        var wasAlone = pressed.getAttribute('aria-expanded') === 'true' && !box.classList.contains('is-all');
        setAll(false);
        if (!wasAlone) { set(pressed, true); }
      });

      /* The arrows of the graph, drawn from where the names stand: "a>b" runs straight from the end of a to the start of b;
         "a~b" leaves a downwards (or upwards), turns, and runs along b's line, for an arrow that has to pass a column;
         "a^b" runs straight up (or down) from a to b, for two works in one column.
         Left, right and the line of a work are those of its name; top and bottom are those of the whole button, dots included. */
      function round(n) { return Math.round(n * 10) / 10; }

      function draw(graph) {
        var svg = graph.querySelector('.rc-edges');
        var path = svg ? svg.querySelector('path') : null;
        if (!path) { return; }
        var frame = graph.getBoundingClientRect();
        if (!frame.width) { return; }
        var gap = 5, head = 5, turn = 7, d = '';
        function place(id) {
          var node = graph.querySelector('[data-node="' + id + '"]');
          if (!node) { return null; }
          var whole = node.getBoundingClientRect();
          var name = (node.querySelector('.rc-name') || node).getBoundingClientRect();
          return { left: name.left - frame.left, right: name.right - frame.left, top: whole.top - frame.top, bottom: whole.bottom - frame.top,
                   x: (name.left + name.right) / 2 - frame.left, y: (name.top + name.bottom) / 2 - frame.top };
        }
        /* the styles say which layout is in use (--rc-layout); the narrow one has arrows of its own */
        var narrow = window.getComputedStyle(graph).getPropertyValue('--rc-layout').replace(/\s/g, '') === 'narrow';
        var edges = (graph.getAttribute(narrow ? 'data-edges-narrow' : 'data-edges') || '').split(' ');
        for (var i = 0; i < edges.length; i++) {
          var kind = edges[i].indexOf('~') > -1 ? '~' : (edges[i].indexOf('^') > -1 ? '^' : '>');
          var ends = edges[i].split(kind);
          var a = place(ends[0]), b = place(ends[1]);
          if (!a || !b) { continue; }
          var x1, y1, x2, y2, angle;
          if (kind === '~') {
            var down = b.y > a.y ? 1 : -1;
            x1 = a.x;
            y1 = down > 0 ? a.bottom + 2 : a.top - 2;
            x2 = b.left - gap;
            y2 = b.y;
            d += 'M' + round(x1) + ' ' + round(y1) + 'V' + round(y2 - down * turn) + 'Q' + round(x1) + ' ' + round(y2) + ' ' + round(x1 + turn) + ' ' + round(y2) + 'H' + round(x2);
            angle = 0;
          } else if (kind === '^') {
            var up = b.y < a.y ? 1 : -1;
            var from = Math.max(a.left, b.left), to = Math.min(a.right, b.right);
            x1 = to > from ? (from + to) / 2 : a.x;
            x2 = x1;
            y1 = up > 0 ? a.top - 1 : a.bottom + 3;
            y2 = up > 0 ? b.bottom + 4 : b.top - 3;
            d += 'M' + round(x1) + ' ' + round(y1) + 'L' + round(x2) + ' ' + round(y2);
            angle = up > 0 ? -Math.PI / 2 : Math.PI / 2;
          } else {
            x1 = a.right + gap;
            y1 = a.y;
            x2 = b.left - gap;
            y2 = b.y;
            d += 'M' + round(x1) + ' ' + round(y1) + 'L' + round(x2) + ' ' + round(y2);
            angle = Math.atan2(y2 - y1, x2 - x1);
          }
          d += 'M' + round(x2 - head * Math.cos(angle - 0.55)) + ' ' + round(y2 - head * Math.sin(angle - 0.55)) + 'L' + round(x2) + ' ' + round(y2) +
               'L' + round(x2 - head * Math.cos(angle + 0.55)) + ' ' + round(y2 - head * Math.sin(angle + 0.55));
        }
        svg.setAttribute('viewBox', '0 0 ' + round(frame.width) + ' ' + round(frame.height));
        path.setAttribute('d', d);
      }

      var graphs = figure.querySelectorAll('.rc-graph');
      function drawAll() { for (var i = 0; i < graphs.length; i++) { draw(graphs[i]); } }
      drawAll();
      window.addEventListener('load', drawAll);
      window.addEventListener('resize', drawAll);
      if (document.fonts && document.fonts.ready) { document.fonts.ready.then(drawAll); }
      if (window.ResizeObserver) {
        var watch = new ResizeObserver(drawAll);
        for (var k = 0; k < graphs.length; k++) { watch.observe(graphs[k]); }
      }
    }());
    </script>
  </section>

</div>
