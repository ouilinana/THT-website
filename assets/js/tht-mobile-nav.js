(function () {
  var MQ = window.matchMedia("(max-width: 1099px)");
  var HEADER_SEL =
    'div[style*="position:sticky"][style*="z-index:50"], div[style*="position: sticky"][style*="z-index:50"]';

  function ariaBool(open) {
    return open
      ? String.fromCharCode(116, 114, 117, 101)
      : String.fromCharCode(102, 97, 108, 115, 101);
  }

  function navCluster(header) {
    var kids = Array.prototype.slice.call(header.children);
    for (var i = 0; i < kids.length; i++) {
      if (kids[i].querySelector && kids[i].querySelector("a[href]")) return kids[i];
    }
    return kids.length > 1 ? kids[1] : null;
  }

  function teardown(root) {
    var btn = root.querySelector(".tht-menu-btn");
    var drawer = root.querySelector(".tht-nav-drawer");
    if (btn) btn.remove();
    if (drawer) drawer.remove();
    var collapsed = root.querySelector(".tht-nav-collapsed");
    if (collapsed) collapsed.classList.remove("tht-nav-collapsed");
    document.body.classList.remove("tht-nav-open");
    delete root.dataset.thtNavReady;
  }

  function setup() {
    var root = document.querySelector("[data-screen-label]");
    if (!root) return;

    if (!MQ.matches) {
      if (root.dataset.thtNavReady) teardown(root);
      return;
    }
    if (root.dataset.thtNavReady === "1") return;

    var header = root.querySelector(HEADER_SEL);
    if (!header) return;
    var nav = navCluster(header);
    if (!nav) return;

    root.dataset.thtNavReady = "1";
    nav.classList.add("tht-nav-collapsed");

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "tht-menu-btn";
    btn.setAttribute("aria-expanded", ariaBool(false));
    btn.setAttribute("aria-controls", "tht-nav-drawer");
    btn.setAttribute("aria-label", "Menu");
    btn.innerHTML = "<span></span><span></span><span></span>";

    var existing = root.querySelector(".tht-nav-drawer");
    if (existing) existing.remove();

    var drawer = document.createElement("nav");
    drawer.id = "tht-nav-drawer";
    drawer.className = "tht-nav-drawer";
    drawer.hidden = true;
    drawer.setAttribute("aria-label", "Navigation");
    drawer.appendChild(nav.cloneNode(true));

    header.appendChild(btn);
    if (header.nextSibling) root.insertBefore(drawer, header.nextSibling);
    else root.appendChild(drawer);

    function setOpen(isOpen) {
      drawer.hidden = !isOpen;
      btn.setAttribute("aria-expanded", ariaBool(isOpen));
      btn.classList.toggle("tht-menu-open", isOpen);
      document.body.classList.toggle("tht-nav-open", isOpen);
    }

    btn.addEventListener("click", function () {
      setOpen(drawer.hidden);
    });

    drawer.addEventListener("click", function (e) {
      if (e.target.closest("a")) setOpen(false);
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setOpen(false);
    });
  }

  function boot() {
    setup();
    if (typeof MutationObserver !== "undefined") {
      var pending = false;
      new MutationObserver(function () {
        if (pending) return;
        pending = true;
        requestAnimationFrame(function () {
          pending = false;
          setup();
        });
      }).observe(document.documentElement, { childList: true, subtree: true });
    }
    if (MQ.addEventListener) MQ.addEventListener("change", setup);
    else if (MQ.addListener) MQ.addListener(setup);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();