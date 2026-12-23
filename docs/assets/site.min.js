/* Docs: mobile menu + SPA guide router */

(() => {
  const qa = (s, r = document) => [...r.querySelectorAll(s)];
  const menus = qa("[data-mobile-menu]");
  const open = document.querySelector("[data-menu-open]");
  const closers = qa("[data-menu-close]");
  const set = (v) => {
    menus.forEach((m) => (m.hidden = !v));
    document.body.style.overflow = v ? "hidden" : "";
  };
  if (open) open.addEventListener("click", () => set(true));
  closers.forEach((el) =>
    el.addEventListener("click", (e) => {
      if (el.tagName === "A" && el.getAttribute("href") === "#") e.preventDefault();
      set(false);
    }),
  );
})();

/* SPA guide: hash URL, no reload */
function bootGuideSpa() {
  const root = document.querySelector("[data-docs-spa]");
  if (!root) return;

  const trail = root.querySelector("[data-guide-groups]");
  const groups = JSON.parse(trail.dataset.guideGroups);
  const panels = [...root.querySelectorAll("[data-doc-panel]")];
  const links = [...document.querySelectorAll("[data-doc-link]")];
  const titleEl = document.querySelector("[data-doc-title]");
  const leadEl = document.querySelector("[data-doc-lead]");
  const titles = JSON.parse(root.getAttribute("data-titles") || "{}");
  const leads = JSON.parse(root.getAttribute("data-leads") || "{}");
  const defaultId = panels[0]?.getAttribute("data-doc-panel") || "installation";

  const show = (id, push) => {
    const slug = Object.hasOwn(titles, id) ? id : defaultId;
    panels.forEach((p) => {
      const on = p.getAttribute("data-doc-panel") === slug;
      p.hidden = !on;
      p.classList.toggle("is-active", on);
    });
    links.forEach((a) => {
      a.classList.toggle("is-active", a.getAttribute("data-doc-link") === slug);
    });
    const activeLink = document.querySelector(".docs-side a.is-active");
    if (activeLink && window.matchMedia("(max-width: 959px)").matches) {
      const strip = activeLink.parentElement;
      strip.scrollLeft = activeLink.offsetLeft - strip.offsetLeft - 8;
    }
    const [label, group] = groups[slug];
    const section = trail.querySelector("li:nth-last-child(2) a");
    section.href = "../#" + group;
    section.firstElementChild.textContent = label;
    trail.querySelector("[aria-current] bdi").textContent = titles[slug];
    const outline = root.querySelector("[data-outline]");
    outline.replaceChildren();
    for (const section of root.querySelectorAll(".doc-panel.is-active h2")) {
      const button = document.createElement("button");
      button.textContent = section.textContent;
      button.onclick = () => section.scrollIntoView({block: "start"});
      outline.append(button);
    }
    outline.parentElement.hidden = !outline.childElementCount;
    if (titleEl) titleEl.textContent = titles[slug] || slug;
    if (leadEl) leadEl.textContent = leads[slug] || "";
    document.title = `${titles[slug] || "Docs"} — Filament File Explorer`;
    const hash = `#${slug}`;
    if (push && location.hash !== hash) {
      history.pushState({ slug }, "", hash);
    } else if (!push && location.hash !== hash) {
      history.replaceState({ slug }, "", hash);
    }
    const main = document.querySelector(".docs-main");
    if (main) main.scrollTop = 0;
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  links.forEach((a) => {
    a.addEventListener("click", (e) => {
      e.preventDefault();
      show(a.getAttribute("data-doc-link"), true);
    });
  });

  window.addEventListener("popstate", () => {
    const id = (location.hash || "").replace(/^#/, "") || defaultId;
    show(id, false);
  });

  const initial = (location.hash || "").replace(/^#/, "") || defaultId;
  show(initial, false);
}

function boot() {
  bootGuideSpa();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", boot);
} else {
  boot();
}
