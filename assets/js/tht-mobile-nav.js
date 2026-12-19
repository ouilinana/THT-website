(function () {
  if (window.thtMobileNavBooted) return;
  window.thtMobileNavBooted = true;
  var MQ = window.matchMedia("(max-width: 1099px)");
  var HEADER_SEL =
    ':scope > div[style*="position:sticky"],' +
    ':scope > div[style*="position: sticky"]';
  var EXPANDED_ON = "\u0074" + "\u0072" + "\u0075" + "\u0065";
  var EXPANDED_OFF = "\u0066" + "\u0061" + "\u006c" + "\u0073" + "\u0065";
  var RETRY_MAX = 200;
  var OPEN_CLASS = "tht-nav-drawer-is-open";
  var delegationBound = false;

  function navCluster(header) {
    var kids = Array.prototype.slice.call(header.children);
    for (var i = 0; i < kids.length; i++) {
      if (kids[i].querySelector && kids[i].querySelector("a[href]")) return kids[i];
    }
    return kids.length > 1 ? kids[1] : null;
  }

  function drawerOpen(root) {
    return root.dataset.thtNavDrawerOpen === "1";
  }

  function syncOpenState(root) {
    var drawer = root.querySelector(".tht-nav-drawer");
    var btn = root.querySelector(".tht-menu-btn");
    if (!drawer || !btn) return;
    var open = drawerOpen(root);
    drawer.classList.toggle(OPEN_CLASS, open);
    btn.setAttribute("aria-expanded", open ? EXPANDED_ON : EXPANDED_OFF);
    btn.classList.toggle("tht-menu-open", open);
    document.body.classList.toggle("tht-nav-open", open);
  }

  function setDrawerOpen(root, open) {
    root.dataset.thtNavDrawerOpen = open ? "1" : "0";
    syncOpenState(root);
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
    delete root.dataset.thtNavDrawerOpen;
  }

  function bindDelegation() {
    if (delegationBound) return;
    delegationBound = true;
    document.addEventListener("click", function (e) {
      var btn = e.target.closest(".tht-menu-btn");
      if (!btn) return;
      var root = document.querySelector("[data-screen-label]");
      if (!root || !root.contains(btn)) return;
      setDrawerOpen(root, !drawerOpen(root));
    });
    document.addEventListener("click", function (e) {
      if (!e.target.closest(".tht-nav-drawer a")) return;
      var root = document.querySelector("[data-screen-label]");
      if (root) setDrawerOpen(root, false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      var root = document.querySelector("[data-screen-label]");
      if (root) setDrawerOpen(root, false);
    });
  }

  function setup() {
    var root = document.querySelector("[data-screen-label]");
    if (!root) return false;

    bindDelegation();

    if (!MQ.matches) {
      if (root.dataset.thtNavReady) teardown(root);
      return false;
    }

    var wiredBtn = root.querySelector(".tht-menu-btn[data-tht-nav-wired='1']");
    var wiredDrawer = root.querySelector(".tht-nav-drawer");
    if (root.dataset.thtNavReady === "1" && wiredBtn && wiredDrawer) {
      syncOpenState(root);
      return true;
    }
    if (root.dataset.thtNavReady === "1") {
      teardown(root);
    }

    var header = root.querySelector(HEADER_SEL);
    if (!header) return false;
    var nav = navCluster(header);
    if (!nav) return false;

    root.dataset.thtNavReady = "1";
    root.dataset.thtNavDrawerOpen = root.dataset.thtNavDrawerOpen || "0";
    nav.classList.add("tht-nav-collapsed");

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "tht-menu-btn";
    btn.dataset.thtNavWired = "1";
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
    drawer.setAttribute("aria-label", "Navigation");
    var drawerNav = nav.cloneNode(true);
    drawerNav.classList.remove("tht-nav-collapsed");
    drawer.appendChild(drawerNav);

    header.appendChild(btn);
    if (header.nextSibling) root.insertBefore(drawer, header.nextSibling);
    else root.appendChild(drawer);

    syncOpenState(root);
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
      }).observe(document.documentElement, { childList: true, subtree: true });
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