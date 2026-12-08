(() => {
  const key = "deltadocs-color-mode";
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  let preference;
  try { preference = localStorage.getItem(key); } catch { /* Storage may be disabled. */ }
  function apply(mode) {
    document.documentElement.dataset.deltadocsColorMode = mode;
    document.querySelectorAll(".deltadocs-color-toggle").forEach(button => {
      const label = `Switch to ${mode === "dark" ? "light" : "dark"} mode`;
      button.setAttribute("aria-label", label);
      button.title = label;
      button.setAttribute("aria-pressed", String(mode === "light"));
    });
  }
  const initial = () => apply(preference === "light" || preference === "dark"
    ? preference : system.matches ? "dark" : "light");
  initial();
  document.addEventListener("DOMContentLoaded", initial);
  system.addEventListener("change", () => {
    if (preference !== "light" && preference !== "dark") initial();
  });
  window.addEventListener("storage", event => {
    if (event.key === key || event.key === null) {
      preference = event.newValue;
      initial();
    }
  });
  let paletteScheme;
  function watchPalette() {
    if (!document.body) return;
    paletteScheme = document.body.getAttribute("data-md-color-scheme");
    new MutationObserver(() => {
      const next = document.body.getAttribute("data-md-color-scheme");
      if (next !== paletteScheme && document.querySelector(".mermaid")) window.location.reload();
      paletteScheme = next;
    }).observe(document.body, { attributes: true, attributeFilter: ["data-md-color-scheme"] });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", watchPalette);
  else watchPalette();
  document.addEventListener("click", event => {
    if (!event.target.closest(".deltadocs-color-toggle")) return;
    preference = document.documentElement.dataset.deltadocsColorMode === "dark" ? "light" : "dark";
    try { localStorage.setItem(key, preference); } catch { /* Keep the in-memory choice. */ }
    apply(preference);
    // Rebuild diagrams whose SVG colors were resolved at render time.
    if (document.querySelector(".mermaid")) window.location.reload();
  });
})();
