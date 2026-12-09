(() => {
  const entries = JSON.parse(document.getElementById("deltadocs-theme-previews").textContent);
  const schemes = new Map(entries.map(entry => [entry.identifier, entry.scheme]));
  const key = "deltadocs-theme-preview";
  const original = document.body.getAttribute("data-md-color-scheme");
  const defaults = JSON.parse(document.getElementById("deltadocs-playground-defaults")?.textContent ?? "{}");
  const siteEntries = defaults.theme?.palette_entries ?? [];
  function defaultColor(role) {
    const mode = document.documentElement.dataset.deltadocsColorMode ?? "dark";
    const entry = selected ? entries.find(entry => entry.identifier === selected) : siteEntries.find(entry => entry.scheme === original);
    const fallback = role === "background" ? (mode === "light" ? "light-0" : "dark-0") : role === "text" ? (mode === "light" ? "dark-3" : "light-3") : "dark-green";
    const value = entry?.modes?.[mode]?.[role] ?? fallback;
    return value.replace(/^var\(--color-(.+)\)$/, "$1");
  }
  const colorNames = ["red", "green", "yellow", "blue", "purple", "aqua", "orange", "gray"]
    .flatMap(name => [`dark-${name}`, name, `light-${name}`]);
  const surfaceColors = [...colorNames,
    ...["dark", "light"].flatMap(scale => Array.from({ length: 7 }, (_, i) => `${scale}-${i}`)),
    ...["bg", "fg"].flatMap(scale => Array.from({ length: 7 }, (_, i) => `${scale}${i}`)),
    "black", "white"];
  const roles = { primary: "Primary", accent: "Accent", background: "Background", text: "Text" };
  const choices = () => surfaceColors;
  const colorKey = `${key}-colors`;
  let colors = {};
  try { colors = JSON.parse(localStorage.getItem(colorKey) ?? "{}"); } catch { /* Storage is optional. */ }
  if (!colors || typeof colors !== "object" || Array.isArray(colors)) colors = {};
  const originalStyles = new Map();
  function override(name, value) {
    if (!originalStyles.has(name)) originalStyles.set(name, {
      value: document.body.style.getPropertyValue(name),
      priority: document.body.style.getPropertyPriority(name),
    });
    const previous = originalStyles.get(name);
    if (value) document.body.style.setProperty(name, value);
    else if (previous.value) document.body.style.setProperty(name, previous.value, previous.priority);
    else document.body.style.removeProperty(name);
  }
  function saveColors() {
    try { localStorage.setItem(colorKey, JSON.stringify(colors)); } catch { /* Keep the choice in memory. */ }
  }
  let selected;
  let resetNotice = false;
  let toastTimer;
  try { selected = localStorage.getItem(key); } catch { /* Storage is optional. */ }
  if (!schemes.has(selected)) selected = null;

  function apply() {
    document.body.setAttribute("data-md-color-scheme", schemes.get(selected) ?? original);
    for (const role of ["primary", "accent"]) {
      const color = selected && surfaceColors.includes(colors[role]) ? `var(--color-${colors[role]})` : selected && /^#[\da-f]{3,8}$/i.test(colors[role] ?? "") ? colors[role] : null;
      override(`--deltadocs-${role}-color`, color);
      const foreground = color ? `color-mix(in srgb, ${color} var(--deltadocs-colored-fg-tint, 100%), transparent)` : null;
      override(`--md-${role}-fg-color`, foreground);
      for (const shade of ["light", "dark"]) override(`--md-${role}-fg-color--${shade}`, foreground);
      if (role === "accent") {
        override("--md-accent-bg-color", color ? `color-mix(in srgb, ${color} var(--deltadocs-colored-bg-tint, 100%), transparent)` : null);
        override("--md-accent-bg-color--light", color ? `color-mix(in srgb, ${color} var(--deltadocs-colored-bg-tint, 15%), transparent)` : null);
      }
    }
    const background = selected && surfaceColors.includes(colors.background) ? `var(--color-${colors.background})` : null;
    const text = selected && surfaceColors.includes(colors.text) ? `var(--color-${colors.text})` : null;
    override("--deltadocs-page-color", background);
    override("--md-default-bg-color", background);
    override("--md-default-bg-color--light", background ? `color-mix(in srgb, ${background} var(--deltadocs-colored-bg-tint, 50%), transparent)` : null);
    for (const [shade, amount] of [["lighter", 95], ["lightest", 90]]) {
      override(`--md-default-bg-color--${shade}`, background ? `color-mix(in srgb, ${background} var(--deltadocs-colored-bg-tint, ${amount}%), var(--deltadocs-text-color))` : null);
    }
    for (const name of ["--md-code-bg-color", "--md-admonition-bg-color", "--md-footer-bg-color", "--md-footer-bg-color--dark"]) {
      override(name, background ? (name.includes("footer") ? `color-mix(in srgb, ${background} var(--deltadocs-colored-bg-tint, 100%), transparent)` : `color-mix(in srgb, ${background} var(--deltadocs-colored-bg-tint, 95%), var(--deltadocs-text-color))`) : null);
    }
    override("--deltadocs-text-color", text);
    const foregroundText = text;
    override("--md-default-fg-color", foregroundText);
    for (const [shade, amount] of [["light", 85], ["lighter", 70], ["lightest", 20]]) {
      override(`--md-default-fg-color--${shade}`, text ? `color-mix(in srgb, ${text} ${amount}%, var(--deltadocs-page-color))` : null);
    }
    for (const name of ["--md-code-fg-color", "--md-code-hl-name-color", "--md-code-hl-generic-color", "--md-code-hl-variable-color", "--md-code-hl-punctuation-color", "--md-primary-bg-color", "--md-primary-bg-color--light", "--md-footer-fg-color"]) override(name, foregroundText);
    override("--md-footer-fg-color--light", text ? "var(--md-default-fg-color--light)" : null);
    override("--md-footer-fg-color--lighter", text ? "var(--md-default-fg-color--lighter)" : null);
  }
  function button(label, identifier) {
    const control = document.createElement("button");
    control.type = "button";
    control.className = "md-button";
    control.dataset.previewScheme = identifier;
    control.textContent = label;
    control.setAttribute("aria-label", `Apply ${identifier} theme`);
    return control;
  }
  function addColorControls(container) {
    for (const [role, title] of Object.entries(roles)) {
      const label = document.createElement("label");
      label.dataset.previewColorControl = "";
      label.append(`${title} `);
      const select = document.createElement("select");
      select.className = "md-button";
      select.setAttribute("aria-label", title);
      select.dataset.previewColor = role;
      choices(role).forEach(name => select.add(new Option(name, name)));
      label.append(select);
      container.append(label);
    }
  }
  function saveSelection() {
    try {
      if (selected) localStorage.setItem(key, selected);
      else localStorage.removeItem(key);
    } catch { /* Keep the choice in memory. */ }
  }
  function playground() {
    const panel = document.querySelector("[data-theme-playground]");
    if (!panel) return;
    if (!panel.childElementCount) {
      const label = document.createElement("label");
      label.append("Scheme ");
      const select = document.createElement("select");
      select.className = "md-button";
      select.dataset.playgroundScheme = "";
      select.setAttribute("aria-label", "Scheme");
      entries.forEach(entry => select.add(new Option(entry.identifier, entry.identifier)));
      label.append(select);
      panel.append(label);
      addColorControls(panel);
      const reset = document.createElement("button");
      reset.type = "button";
      reset.className = "md-button";
      reset.dataset.previewReset = "";
      reset.textContent = "Reset to site default";
      panel.append(reset);
    }
    panel.querySelector("[data-playground-scheme]").value = selected ?? original;
    panel.querySelectorAll("[data-preview-color]").forEach(select => {
      const role = select.dataset.previewColor;
      const value = colors[role] || defaultColor(role);
      if (![...select.options].some(option => option.value === value)) select.add(new Option(value, value));
      select.value = value;
    });
  }
  function refresh() {
    apply();
    document.dispatchEvent(new Event("deltadocs-preview-change"));
    playground();
    document.querySelectorAll(".md-typeset table tbody tr").forEach(row => {
      const identifier = [...row.querySelectorAll("td code")]
        .map(code => code.textContent)
        .find(value => schemes.has(value));
      if (!schemes.has(identifier) || row.querySelector("[data-preview-scheme]")) return;
      const table = row.closest("table");
      if (!table.querySelector("[data-preview-column]")) {
        const header = document.createElement("th");
        header.scope = "col";
        header.dataset.previewColumn = "";
        header.textContent = "Preview";
        table.tHead?.rows[0].append(header);
      }
      row.insertCell().append(button("Apply", identifier));
    });
    document.querySelectorAll("[data-preview-scheme]").forEach(control => {
      const active = control.dataset.previewScheme === selected;
      control.textContent = active ? "Applied" : "Apply";
      control.setAttribute("aria-pressed", String(active));
    });
    let status = document.getElementById("deltadocs-preview-status");
    if (!status) {
      status = document.createElement("div");
      status.id = "deltadocs-preview-status";
      status.className = "md-dialog md-typeset deltadocs-preview-status";
      const message = document.createElement("span");
      message.className = "md-dialog__inner";
      message.setAttribute("role", "status");
      const reset = document.createElement("button");
      reset.type = "button";
      reset.className = "md-button";
      reset.dataset.previewReset = "";
      reset.textContent = "Reset";
      reset.setAttribute("aria-label", "Reset theme to default");
      status.append(message);
      status.append(reset);
      document.body.append(status);
    }
    status.classList.toggle("md-dialog--active", Boolean(selected) || resetNotice);
    status.firstChild.textContent = selected ? `Scheme: ${selected}` : resetNotice ? "Default theme restored" : "";
    status.querySelector("[data-preview-reset]").hidden = !selected;

  }
  document.addEventListener("change", event => {
    const select = event.target.closest("[data-preview-color], [data-playground-scheme]");
    if (!select) return;
    if (select.hasAttribute("data-playground-scheme")) {
      selected = schemes.has(select.value) ? select.value : null;
      if (!selected) colors = {};
    } else {
      if (!selected) selected = entries.find(entry => entry.identifier === original)?.identifier ?? "gruvbox";
      colors[select.dataset.previewColor] = select.value;
    }
    saveSelection();
    saveColors();
    refresh();
  });
  document.addEventListener("click", event => {
    const control = event.target.closest("[data-preview-scheme], [data-preview-reset]");
    if (!control) return;
    selected = control.dataset.previewScheme ?? null;
    if (!selected) {
      colors = {};
      saveColors();
    }
    clearTimeout(toastTimer);
    resetNotice = !selected;
    if (resetNotice) toastTimer = setTimeout(() => {
      resetNotice = false;
      refresh();
    }, 4000);
    saveSelection();
    refresh();
  });
  // Restore the saved preview before diagrams are rendered.
  window.deltadocsThemePreview = {
    get values() { return { scheme: selected, ...colors }; },
    get currentValues() {
      return {
        scheme: selected ?? original,
        ...Object.fromEntries(Object.keys(roles).map(role => [role, colors[role] || defaultColor(role)])),
      };
    },
    reset() {
      selected = null;
      colors = {};
      saveSelection();
      saveColors();
      refresh();
    },
  };
  apply();
  function initialize() {
    refresh();
    new MutationObserver(playground).observe(document.documentElement, { attributes: true, attributeFilter: ["data-deltadocs-color-mode"] });
    if (typeof document$ !== "undefined") document$.subscribe(refresh);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize, { once: true });
  } else {
    initialize();
  }
})();
