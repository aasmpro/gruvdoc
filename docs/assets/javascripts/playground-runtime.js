// Docs-only settings must be applied before the shared diagram adapter initializes.
(() => {
  let settings;
  try { settings = JSON.parse(localStorage.getItem("deltadocs-playground-settings") ?? "{}"); } catch { return; }
  if (!settings || typeof settings !== "object") return;
  const fonts = ["JetBrains Mono", "Inter", "Roboto", "Roboto Mono", "Fira Code", "Source Code Pro"];
  const names = ["blue", "green", "red", "yellow", "purple", "aqua", "orange"]
    .flatMap(name => [`dark-${name}`, name, `light-${name}`]);
  function update(config) {
    if (fonts.includes(settings.diagramFont)) {
      config.font = { ...(typeof config.font === "object" ? config.font : {}), family: settings.diagramFont };
    }
    const colors = Array.isArray(settings.diagramColors) ? settings.diagramColors.filter(color => names.includes(color)) : [];
    const mode = ["palette", "strict", "shades"].includes(settings.diagramMode) ? settings.diagramMode : "palette";
    if (Array.isArray(settings.diagramColors) || settings.diagramMode) {
      config.palette = { colors, strict: mode !== "palette", shades: mode === "shades" };
      if (!colors.length) {
        config.palette.colors = [];
        config.palette.inherit = true;
      }
    }
    return config;
  }
  for (const id of ["deltadocs-diagrams", "deltadocs-palette-entries"]) {
    const element = document.getElementById(id);
    if (!element) continue;
    const data = JSON.parse(element.textContent);
    if (Array.isArray(data)) data.forEach(entry => { entry.diagrams = update(entry.diagrams ?? {}); });
    else update(data);
    element.textContent = JSON.stringify(data);
  }
})();
