(() => {
  const key = "deltadocs-color-mode";
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  const defaultMode = document.currentScript?.dataset.defaultMode || "auto";
  const switchable = document.currentScript?.dataset.switchable !== "false";
  let preference;
  try { if (switchable) preference = localStorage.getItem(key); } catch { /* Storage may be disabled. */ }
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
    ? preference : defaultMode === "dark" || defaultMode === "light"
      ? defaultMode : system.matches ? "dark" : "light");
  initial();
  document.addEventListener("DOMContentLoaded", initial);
  system.addEventListener("change", () => {
    if (preference !== "light" && preference !== "dark") initial();
  });
  window.addEventListener("storage", event => {
    if (switchable && (event.key === key || event.key === null)) {
      preference = event.newValue;
      initial();
    }
  });
  document.addEventListener("click", event => {
    if (!switchable || !event.target.closest(".deltadocs-color-toggle")) return;
    preference = document.documentElement.dataset.deltadocsColorMode === "dark" ? "light" : "dark";
    try { localStorage.setItem(key, preference); } catch { /* Keep the in-memory choice. */ }
    apply(preference);
  });
})();
