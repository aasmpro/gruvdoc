// Instant navigation replaces the container, while the shared masthead persists.
document$.subscribe(() => {
  const state = document.querySelector("#deltadocs-tabs-state");
  const tabs = document.querySelector(".deltadocs-masthead > .md-tabs");
  if (!state || !tabs) return;

  const items = tabs.querySelectorAll(".md-tabs__item");
  state.content.querySelectorAll(".md-tabs__item").forEach((source, index) => {
    const item = items[index];
    if (!item) return;
    const active = source.classList.contains("md-tabs__item--active");
    item.classList.toggle("md-tabs__item--active", active);
    const link = item.querySelector("a");
    const sourceLink = source.querySelector("a");
    if (!link || !sourceLink) return;
    // Resolve against the new page, rather than retaining the previous page's path.
    link.href = new URL(sourceLink.getAttribute("href"), location.href).href;
    if (active) link.setAttribute("aria-current", "true");
    else link.removeAttribute("aria-current");
  });
});
