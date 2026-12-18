(function () {
  var MQ = window.matchMedia("(max-width: 1099px)");
  var HEADER_SEL =
    ':scope > div[style*="position:sticky"],' +
    ':scope > div[style*="position: sticky"]';
  var EXPANDED_ON = "\u0074" + "\u0072" + "\u0075" + "\u0065";
  var EXPANDED_OFF = "\u0066" + "\u0061" + "\u006c" + "\u0073" + "\u0065";
  var RETRY_MAX = 200;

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
    if (!root) return false;

    if (!MQ.matches) {
      if (root.dataset.thtNavReady) teardown(root);
      return true;
    }

    if (root.dataset.thtNavReady === "1" && root.querySelector(".tht-menu-btn")) {
      return true;
    }
    if (root.dataset.thtNavReady === "1" && !root.querySelector(".tht-menu-btn")) {
      delete root.dataset.thtNavReady;
    }

    var header = root.querySelector(HEADER_SEL);
    if (!header) return false;
    var nav = navCluster(header);
    if (!nav) return false;

    root.dataset.thtNavReady = "1";
    nav.classList.add("tht-nav-collapsed");

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "tht-menu-btn";
    btn.setAttribute("aria-expanded", EXPANDED_OFF);
    btn.setAttribute("aria-controls", "tht-nav-drawer");
    btn.setAttribute("aria-label", "Menu");
    btn.innerHTML = "<span></span><span></span><span></span>";

    root.querySelectorAll(".tht-nav-drawer").forEach(function (d) {
      d.remove();
    });

    var drawer = document.createElement("nav");
    drawer.id = "tht-nav-drawer";
    drawer.className = "tht-nav-drawer";
    drawer.setAttribute("hidden", "");
    drawer.setAttribute("aria-label", "Navigation");
    drawer.appendChild(nav.cloneNode(1));

    header.appendChild(btn);
    if (header.nextSibling) root.insertBefore(drawer, header.nextSibling);
    else root.appendChild(drawer);

    function setOpen(opening) {
      if (opening) drawer.removeAttribute("hidden");
      else drawer.setAttribute("hidden", "");
      btn.setAttribute("aria-expanded", opening ? EXPANDED_ON : EXPANDED_OFF);
      btn.classList.toggle("tht-menu-open", opening);
      document.body.classList.toggle("tht-nav-open", opening);
    }

    btn.addEventListener("click", function () {
      setOpen(drawer.hasAttribute("hidden"));
    });

    drawer.addEventListener("click", function (e) {
      if (e.target.closest("a")) setOpen(0);
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setOpen(0);
    });

    return true;
  }

  function retryUntilReady() {
    var attempt = 0;
    function tick() {
      if (!MQ.matches) return;
      var done = setup();
      if (done && document.querySelector(".tht-menu-btn")) return;
      if (attempt >= RETRY_MAX) return;
      attempt += 1;
      requestAnimationFrame(tick);
    }
    tick();
    var polls = 0;
    var pollId = window.setInterval(function () {
      if (!MQ.matches) {
        window.clearInterval(pollId);
        return;
      }
      setup();
      polls += 1;
      if (document.querySelector(".tht-menu-btn") || polls > 150) {
        window.clearInterval(pollId);
      }
    }, 100);
  }

  function boot() {
    setup();
    retryUntilReady();
    if (typeof MutationObserver !== "undefined") {
      var pending = 0;
      new MutationObserver(function () {
        if (pending) return;
        pending = 1;
        requestAnimationFrame(function () {
          pending = 0;
          setup();
          retryUntilReady();
        });
      }).observe(document.documentElement, { childList: 1, subtree: 1 });
    }
    if (MQ.addEventListener) MQ.addEventListener("change", setup);
    else if (MQ.addListener) MQ.addListener(setup);
    window.addEventListener("load", function () {
      setup();
      retryUntilReady();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();