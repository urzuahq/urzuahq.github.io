(function () {
  "use strict";
  var input = document.getElementById("docs-search-input");
  var index = window.URZUA_DOCS_INDEX;
  var script = document.currentScript || document.querySelector('script[src$="assets/search.js"]');
  if (!input || !index || !script) return;
  var root = new URL("../docs/", script.src);
  var MAX = 10;
  var list = document.createElement("ul");
  list.className = "search-results";
  list.id = "docs-search-results";
  list.hidden = true;
  var status = document.createElement("p");
  status.className = "search-status";
  status.setAttribute("role", "status");
  status.setAttribute("aria-live", "polite");
  input.setAttribute("aria-controls", list.id);
  input.setAttribute("aria-expanded", "false");
  input.parentNode.appendChild(status);
  input.parentNode.appendChild(list);

  var docs = index.map(function (e) {
    return {
      e: e,
      title: e.t.toLowerCase(),
      heads: e.h.map(function (h) { return h[0].toLowerCase(); }),
      text: e.x.toLowerCase()
    };
  });

  function search(query) {
    var terms = query.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) return [];
    var hits = [];
    docs.forEach(function (d) {
      var score = 0, head = -1, pos = -1;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i], s = 0;
        if (d.title.indexOf(t) >= 0) s = 100;
        for (var j = 0; j < d.heads.length; j++) {
          if (d.heads[j].indexOf(t) >= 0) {
            if (head < 0) head = j;
            s = Math.max(s, 10);
            break;
          }
        }
        var p = d.text.indexOf(t);
        if (p >= 0) {
          if (pos < 0 || p < pos) pos = p;
          s = Math.max(s, 1);
        }
        if (!s) return;
        score += s;
      }
      hits.push({ d: d, score: score, head: head, pos: pos });
    });
    hits.sort(function (a, b) {
      return b.score - a.score || (a.d.e.t < b.d.e.t ? -1 : a.d.e.t > b.d.e.t ? 1 : 0);
    });
    return hits;
  }

  function snippet(d, pos) {
    if (pos < 0) return d.e.x.slice(0, 120);
    var start = Math.max(0, pos - 50);
    return (start ? "…" : "") + d.e.x.slice(start, pos + 90) + "…";
  }

  function render(hits, query) {
    list.textContent = "";
    if (!query.trim()) {
      list.hidden = true;
      status.textContent = "";
      input.setAttribute("aria-expanded", "false");
      return;
    }
    status.textContent = hits.length === 0 ? "No results" : hits.length === 1 ? "1 result" : hits.length + " results" + (hits.length > MAX ? ", first " + MAX + " shown" : "");
    input.setAttribute("aria-expanded", hits.length ? "true" : "false");
    hits.slice(0, MAX).forEach(function (h) {
      var e = h.d.e;
      var li = document.createElement("li");
      var a = document.createElement("a");
      var url = new URL(e.u, root);
      if (h.head >= 0) url.hash = e.h[h.head][1];
      a.href = url.href;
      a.textContent = e.t;
      li.appendChild(a);
      if (h.head >= 0) {
        var sec = document.createElement("span");
        sec.className = "search-heading";
        sec.textContent = e.h[h.head][0];
        li.appendChild(sec);
      }
      var snip = document.createElement("span");
      snip.className = "search-snippet";
      snip.textContent = snippet(h.d, h.pos);
      li.appendChild(snip);
      list.appendChild(li);
    });
    list.hidden = !hits.length;
  }

  input.addEventListener("input", function () {
    render(search(input.value), input.value);
  });
  input.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") {
      input.value = "";
      render([], "");
    }
  });
})();
