(function () {
  if (!navigator.clipboard) return;
  document.querySelectorAll("pre > code").forEach(function (code) {
    var pre = code.parentNode;
    var wrap = document.createElement("div");
    wrap.className = "code";
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy";
    btn.setAttribute("aria-live", "polite");
    btn.textContent = "copy";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(btn);
    wrap.appendChild(pre);
    var timer;
    btn.addEventListener("click", function () {
      var text = code.textContent;
      if (code.classList.contains("language-sh")) text = text.replace(/^\$ /gm, "");
      var show = function (label) {
        btn.textContent = label;
        clearTimeout(timer);
        timer = setTimeout(function () { btn.textContent = "copy"; }, 1500);
      };
      navigator.clipboard.writeText(text).then(function () { show("copied"); }, function () { show("failed"); });
    });
  });
})();
