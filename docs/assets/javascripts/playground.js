(() => {
  const key = "deltadocs-playground-settings";
  const fonts = {
    "JetBrains Mono": '"JetBrains Mono", monospace',
    "Inter": '"Inter", sans-serif',
    "Roboto": '"Roboto", sans-serif',
    "Roboto Mono": '"Roboto Mono", monospace',
    "Fira Code": '"Fira Code", monospace',
    "Source Code Pro": '"Source Code Pro", monospace',
  };
  const hues = ["blue", "green", "red", "yellow", "purple", "aqua", "orange"];
  const fields = {
    typography: {
      textFont: ["Text font", Object.keys(fonts)],
      codeFont: ["Code font", Object.keys(fonts)],
    },
    diagrams: {
      diagramFont: ["Diagram font", Object.keys(fonts)],
      diagramColors: ["Diagram colors", hues.flatMap(name => [`dark-${name}`, name, `light-${name}`])],
      diagramMode: ["Diagram color mode", ["palette", "strict", "shades"]],
    },
    icons: {
      iconSet: ["Icon set", ["lucide", "material", "fontawesome", "octicons", "tabler", "hugeicons", "phosphor", "remix"]],
    },
  };
  const configKeys = {
    textFont: "theme.font.text",
    codeFont: "theme.font.code",
    diagramFont: "theme.font.diagram",
    diagramColors: "theme.palette.diagram",
    diagramMode: "theme.palette.diagram_mode",
    iconSet: "theme.icon_set",
  };
  const definitions = Object.assign({}, ...Object.values(fields));
  let settings = {};
  try { settings = JSON.parse(localStorage.getItem(key) ?? "{}"); } catch { /* Storage is optional. */ }
  if (!settings || typeof settings !== "object" || Array.isArray(settings)) settings = {};
  for (const name of Object.keys(settings)) {
    if (name === "diagramColors" && Array.isArray(settings[name])) {
      settings[name] = [...new Set(settings[name].filter(color => definitions[name][1].includes(color)))];
    } else if (!definitions[name]?.[1].includes(settings[name])) delete settings[name];
  }
  const originals = new WeakMap();
  function style(element, property, value) {
    let saved = originals.get(element);
    if (!saved) { saved = new Map(); originals.set(element, saved); }
    if (!saved.has(property)) saved.set(property, [element.style.getPropertyValue(property), element.style.getPropertyPriority(property)]);
    const [original, priority] = saved.get(property);
    if (value) element.style.setProperty(property, value, "important");
    else if (original) element.style.setProperty(property, original, priority);
    else element.style.removeProperty(property);
  }
  function save() {
    try { localStorage.setItem(key, JSON.stringify(settings)); } catch { /* Keep in memory. */ }
  }
  const iconData = window.deltadocsPlaygroundIcons;
  const iconNodes = {};
  const iconRoles = new Map();
  function signature(svg) {
    return (svg.getAttribute("viewBox") ?? "") + svg.innerHTML.replace(/>\s+</g, "><").trim();
  }
  if (iconData) {
    for (const [set, roles] of Object.entries(iconData.sets)) {
      iconNodes[set] = {};
      for (const [role, source] of Object.entries(roles)) {
        const template = document.createElement("template");
        template.innerHTML = source;
        const svg = template.content.querySelector("svg");
        iconNodes[set][role] = svg;
        if (!iconRoles.has(signature(svg))) iconRoles.set(signature(svg), role);
      }
    }
  }
  function applyIcons() {
    if (!iconData) return;
    const selected = settings.iconSet ?? "lucide";
    for (const [property, role] of Object.entries(iconData.css)) {
      const value = settings.iconSet ? `url("data:image/svg+xml,${encodeURIComponent(iconData.sets[selected][role])}")` : null;
      style(document.body, property, value);
    }
    document.querySelectorAll(".md-icon svg, .md-logo svg, .deltadocs-color-toggle svg").forEach(svg => {
      const role = svg.dataset.playgroundRole ?? iconRoles.get(signature(svg));
      if (!role || svg.dataset.playgroundSet === selected) return;
      const replacement = iconNodes[selected][role].cloneNode(true);
      replacement.dataset.playgroundRole = role;
      replacement.dataset.playgroundSet = selected;
      svg.replaceWith(replacement);
    });
  }
  function apply() {
    applyIcons();
    style(document.body, "--md-text-font-family", fonts[settings.textFont]);
    style(document.body, "--md-code-font-family", fonts[settings.codeFont]);
  }

  function mount() {
    document.querySelectorAll("[data-playground-settings]").forEach(panel => {
      const group = panel.dataset.playgroundSettings;
      if (!panel.childElementCount) {
        for (const [name, [title, options]] of Object.entries(fields[group])) {
          const label = document.createElement("label");
          label.append(title);
          const select = document.createElement("select");
          select.dataset.playgroundSetting = name;
          select.setAttribute("aria-label", title);
          select.title = configKeys[name];
          if (name === "diagramColors") {
            select.multiple = true;
            select.size = 5;
            label.classList.add("deltadocs-playground-multiselect");
          } else select.add(new Option("Site default", ""));
          options.forEach(value => select.add(new Option(value, value)));
          label.append(select);
          panel.append(label);
        }
        const reset = document.createElement("button");
        reset.type = "button";
        reset.className = "md-button";
        reset.dataset.playgroundReset = group;
        reset.textContent = `Reset ${group}`;
        panel.append(reset);
      }
      panel.querySelectorAll("select").forEach(select => {
        const value = settings[select.dataset.playgroundSetting];
        if (select.multiple) {
          [...select.options].forEach(option => { option.selected = (value ?? []).includes(option.value); });
        } else select.value = value ?? "";
      });
    });
    apply();

  }
  document.addEventListener("change", event => {
    const name = event.target.dataset.playgroundSetting;
    if (!definitions[name]) return;
    if (name === "diagramColors") {
      settings[name] = [...event.target.selectedOptions].map(option => option.value)
        .filter(value => definitions[name][1].includes(value));
    } else if (definitions[name][1].includes(event.target.value)) settings[name] = event.target.value;
    else delete settings[name];
    save();
    if (name.startsWith("diagram")) window.location.reload();
    else apply();
  });
  document.addEventListener("click", event => {
    const group = event.target.closest("[data-playground-reset]")?.dataset.playgroundReset;
    if (!fields[group]) return;
    Object.keys(fields[group]).forEach(name => delete settings[name]);
    save();
    if (group === "diagrams") window.location.reload();
    else mount();
  });
  function initialize() {
    mount();
    if (typeof document$ !== "undefined") document$.subscribe(mount);
    // Update interface icons inserted during navigation.
    new MutationObserver(records => {
      if (records.some(record => [...record.addedNodes].some(node => node.nodeType === 1 && (node.matches("svg") || node.querySelector(".md-icon svg"))))) apply();
    }).observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initialize, { once: true });
  else initialize();
})();
