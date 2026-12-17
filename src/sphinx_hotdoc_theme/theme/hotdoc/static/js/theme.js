(function () {
  var root = document.documentElement;

  function apply(mode) {
    root.setAttribute("data-bs-theme", mode);
    document.getElementById("hd-css-light").media = mode === "light" ? "all" : "not all";
    document.getElementById("hd-css-dark").media = mode === "dark" ? "all" : "not all";
  }

  function stored() {
    try { return localStorage.getItem("hd-mode"); } catch (e) { return null; }
  }

  // Turn nested sidebar lists into an accordion: one open branch per level.
  function accordion() {
    var count = 0;
    document.querySelectorAll(".hd-sidebar li").forEach(function (li) {
      var sub = li.querySelector(":scope > ul");
      var link = li.querySelector(":scope > a");
      if (!sub || !link) { return; }
      var open = li.classList.contains("current");
      var id = "hd-nav-" + (++count);
      var parent = li.parentElement;
      if (!parent.id) { parent.id = "hd-nav-group-" + count; }

      sub.id = id;
      sub.classList.add("collapse");
      if (open) { sub.classList.add("show"); }
      sub.setAttribute("data-bs-parent", "#" + parent.id);

      var button = document.createElement("button");
      button.type = "button";
      button.className = "hd-nav-toggle";
      button.setAttribute("data-bs-toggle", "collapse");
      button.setAttribute("data-bs-target", "#" + id);
      button.setAttribute("aria-controls", id);
      button.setAttribute("aria-expanded", open ? "true" : "false");
      button.setAttribute("aria-label", "Toggle " + link.textContent.trim());
      li.classList.add("hd-has-children");
      li.insertBefore(button, sub);
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    accordion();
    var button = document.getElementById("hd-theme-toggle");
    if (button) {
      button.addEventListener("click", function () {
        var next = root.getAttribute("data-bs-theme") === "dark" ? "light" : "dark";
        try { localStorage.setItem("hd-mode", next); } catch (e) {}
        apply(next);
      });
    }

    // Follow OS changes unless the user made an explicit choice.
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function (e) {
      if (!stored()) { apply(e.matches ? "dark" : "light"); }
    });
  });
})();
