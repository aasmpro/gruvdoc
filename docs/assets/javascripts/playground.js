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
  const previews = JSON.parse(document.getElementById("deltadocs-theme-previews")?.textContent ?? "[]");
  const defaults = JSON.parse(document.getElementById("deltadocs-playground-defaults")?.textContent ?? "{}");
  function defaultValue(name) {
    const border = defaults.theme?.style?.border ?? {};
    const palette = defaults.theme?.diagrams?.palette ?? {};
    const mode = document.documentElement.dataset.deltadocsColorMode ?? "dark";
    const site = defaults.theme?.palette_entries?.[0];
    const code = site?.code?.[mode];
    const scheme = code ? previews.find(entry => JSON.stringify(entry.syntax?.[mode]) === JSON.stringify(code))?.identifier : null;
    return {
      surfaceMode: defaults.theme?.surface_mode ?? "translucent",
      borderSize: border.size ?? "0",
      borderColor: border.color ?? "text",
      borderRadius: border.radius ?? "0.2rem",
      codeScheme: scheme ?? "inherit",
      textFont: defaults.font?.text ?? "sans-serif",
      codeFont: defaults.font?.code ?? "monospace",
      diagramFont: JSON.parse(document.getElementById("deltadocs-diagram-font")?.textContent ?? '"JetBrains Mono"'),
      diagramMode: palette.shades ? "shades" : palette.strict ? "strict" : "palette",
      iconSet: defaults.icons?.menu?.split("/")[0] ?? "lucide",
    }[name];
  }
  const percentages = Array.from({ length: 101 }, (_, i) => String(i));
  const fields = {
    appearance: {
      surfaceMode: ["Surface appearance", ["translucent", "opaque"]],
      backgroundTint: ["Background tint", percentages],
      foregroundTint: ["Foreground tint", percentages],
    },
    borders: {
      borderSize: ["Border width", ["0", "0.5px", "1px", "2px", "3px"]],
      borderColor: ["Border color", ["text", "primary", "accent", "background", ...hues]],
      borderRadius: ["Corner radius", ["0", "0.2rem", "0.4rem", "0.8rem", "1.2rem"]],
    },
    code: {
      codeScheme: ["Code color scheme", ["inherit", ...previews.map(entry => entry.identifier)]],
    },
    typography: {
      textFont: ["Text font", Object.keys(fonts)],
      codeFont: ["Code font", Object.keys(fonts)],
    },
    diagrams: {
      diagramFont: ["Diagram font", Object.keys(fonts)],
      diagramMode: ["Diagram color mode", ["palette", "strict", "shades"]],
      diagramColors: ["Diagram colors", hues.flatMap(name => [`dark-${name}`, name, `light-${name}`])],
    },
    icons: {
      iconSet: ["Icon set", ["lucide", "material", "fontawesome", "octicons", "tabler", "hugeicons", "phosphor", "remix"]],
    },
  };
  const configKeys = {
    surfaceMode: "theme.surface_mode",
    backgroundTint: "theme.palette.colored_bg_tint",
    foregroundTint: "theme.palette.colored_fg_tint",
    borderSize: "theme.style.border.size",
    borderColor: "theme.style.border.color",
    borderRadius: "theme.style.border.radius",
    codeScheme: "theme.palette.code",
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
  const codeTokens = ["fg", "bg", "hl-number", "hl-special", "hl-function", "hl-constant", "hl-keyword", "hl-string", "hl-operator", "hl-comment", "hl-name", "hl-generic", "hl-variable", "hl-punctuation"];
  function apply() {
    applyIcons();
    style(document.body, "--md-text-font-family", fonts[settings.textFont]);
    style(document.body, "--md-code-font-family", fonts[settings.codeFont]);
    const body = document.body;
    for (const [name, property] of [["backgroundTint", "colored-bg-tint"], ["foregroundTint", "colored-fg-tint"]]) {
      style(body, `--deltadocs-${property}`, settings[name] !== undefined ? `${settings[name]}%` : null);
    }
    style(body, "--deltadocs-surface-base", settings.surfaceMode === "opaque" ? "var(--deltadocs-page-color)" : settings.surfaceMode === "translucent" ? "transparent" : null);
    for (const role of ["primary", "accent"]) {
      style(body, `--md-${role}-fg-color--transparent`, settings.surfaceMode ? `color-mix(in srgb, var(--deltadocs-${role}-color) var(--deltadocs-colored-bg-tint, 15%), var(--deltadocs-surface-base))` : null);
    }
    style(body, "--deltadocs-border-size", settings.borderSize === "0" ? "0px" : settings.borderSize);
    style(body, "--deltadocs-border-radius", settings.borderRadius);
    const border = settings.borderColor;
    const borderValue = border === "text" ? "var(--deltadocs-text-color)" : border === "background" ? "var(--deltadocs-page-color)" : ["primary", "accent"].includes(border) ? `var(--deltadocs-${border}-color)` : border ? `var(--color-${border})` : null;
    style(body, "--deltadocs-border-color", borderValue ? `color-mix(in srgb, ${borderValue} var(--deltadocs-colored-fg-tint, 100%), transparent)` : null);
    const mode = document.documentElement.dataset.deltadocsColorMode ?? "dark";
    const syntax = previews.find(entry => entry.identifier === settings.codeScheme)?.syntax?.[mode];
    body.toggleAttribute("data-playground-code", Boolean(syntax));
    for (const token of codeTokens) {
      const property = `--md-code-${token}-color`;
      if (syntax) body.style.setProperty(property, syntax[token], "important");
      else if (body.style.getPropertyPriority(property) === "important") body.style.removeProperty(property);
    }
    updateExport();
  }

  function mount() {
    apply();
    document.querySelectorAll("[data-playground-settings]").forEach(panel => {
      const group = panel.dataset.playgroundSettings;
      if (!panel.childElementCount) {
        for (const [name, [title, options]] of Object.entries(fields[group])) {
          if (name === "diagramColors") {
            const group = document.createElement("fieldset");
            group.className = "deltadocs-playground-multiselect";
            const legend = document.createElement("legend");
            legend.textContent = title;
            const choices = document.createElement("div");
            choices.className = "deltadocs-playground-color-options";
            for (const color of options) {
              const button = document.createElement("button");
              button.type = "button";
              button.className = "md-button";
              button.dataset.diagramColor = color;
              button.style.setProperty("--swatch-color", `var(--color-${color})`);
              button.textContent = color;
              choices.append(button);
            }
            const clear = document.createElement("button");
            clear.type = "button";
            clear.className = "md-button";
            clear.dataset.diagramColorsClear = "";
            clear.textContent = "Inherit primary and accent";
            const apply = document.createElement("button");
            apply.type = "button";
            apply.className = "md-button";
            apply.dataset.diagramColorsApply = "";
            apply.textContent = "Apply diagram colors";
            const status = document.createElement("p");
            status.dataset.diagramColorsStatus = "";
            status.setAttribute("role", "status");
            group.append(legend, choices, clear, apply, status);
            panel.append(group);
            continue;
          }
          const label = document.createElement("label");
          label.append(title);
          if (name.endsWith("Tint")) {
            label.classList.add("deltadocs-playground-range");
            label.textContent = "";
            const heading = document.createElement("span");
            heading.textContent = title;
            const input = document.createElement("input");
            input.type = "range";
            input.min = "0";
            input.max = "100";
            input.dataset.playgroundSetting = name;
            input.setAttribute("aria-label", title);
            input.title = configKeys[name];
            const output = document.createElement("output");
            label.append(heading, input, output);
            panel.append(label);
            continue;
          }
          const select = document.createElement("select");
          select.className = "md-button";
          select.dataset.playgroundSetting = name;
          select.setAttribute("aria-label", title);
          select.title = configKeys[name];
          options.forEach(value => select.add(new Option(value, value)));
          const configured = defaultValue(name);
          if (!options.includes(configured)) select.add(new Option(configured, configured));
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
      panel.querySelectorAll("[data-diagram-color]").forEach(button => {
        button.setAttribute("aria-pressed", String((settings.diagramColors ?? []).includes(button.dataset.diagramColor)));
      });
      const status = panel.querySelector("[data-diagram-colors-status]");
      if (status) status.textContent = settings.diagramColors?.length ? `${settings.diagramColors.length} colors selected. Apply to refresh diagrams.` : "Inheriting primary and accent colors. Apply to refresh diagrams.";
      panel.querySelectorAll('input[type="range"]').forEach(input => {
        const name = input.dataset.playgroundSetting;
        const property = name === "backgroundTint" ? "colored-bg-tint" : "colored-fg-tint";
        input.value = settings[name] ?? (parseFloat(getComputedStyle(document.body).getPropertyValue(`--deltadocs-${property}`)) || 0);
        input.style.setProperty("--range-progress", `${input.value}%`);
        input.nextElementSibling.value = `${input.value}%`;
        input.nextElementSibling.title = settings[name] === undefined ? "Site default" : "Custom tint";
      });
      panel.querySelectorAll("select").forEach(select => {
        const name = select.dataset.playgroundSetting;
        const value = settings[name];
        select.value = value ?? defaultValue(name);
      });
    });
  }
  document.addEventListener("input", event => {
    const name = event.target.dataset.playgroundSetting;
    if (!name?.endsWith("Tint") || !definitions[name]?.[1].includes(event.target.value)) return;
    settings[name] = event.target.value;
    event.target.style.setProperty("--range-progress", `${event.target.value}%`);
    event.target.nextElementSibling.value = `${event.target.value}%`;
    event.target.nextElementSibling.title = "Custom tint";
    save();
    apply();
  });
  document.addEventListener("change", event => {
    const name = event.target.dataset.playgroundSetting;
    if (!definitions[name]) return;
    if (definitions[name][1].includes(event.target.value)) settings[name] = event.target.value;
    else delete settings[name];
    save();
    if (name.startsWith("diagram")) window.location.reload();
    else apply();
  });
  document.addEventListener("click", event => {
    const color = event.target.closest("[data-diagram-color]")?.dataset.diagramColor;
    if (color && definitions.diagramColors[1].includes(color)) {
      const selected = new Set(settings.diagramColors ?? []);
      if (selected.has(color)) selected.delete(color);
      else selected.add(color);
      settings.diagramColors = [...selected];
      save();
      mount();
      return;
    }
    if (event.target.closest("[data-diagram-colors-clear]")) {
      settings.diagramColors = [];
      save();
      mount();
      return;
    }
    if (event.target.closest("[data-diagram-colors-apply]")) {
      window.location.reload();
      return;
    }
    const group = event.target.closest("[data-playground-reset]")?.dataset.playgroundReset;
    if (!fields[group]) return;
    Object.keys(fields[group]).forEach(name => delete settings[name]);
    save();
    if (group === "diagrams") window.location.reload();
    else mount();
  });
  function updateExport() {
    const output = document.querySelector("[data-playground-toml]");
    if (!output) return;
    const tables = new Map();
    function add(path, value) {
      const parts = path.split(".");
      const name = parts.pop();
      const table = parts.join(".");
      if (!tables.has(table)) tables.set(table, []);
      tables.get(table).push(`${name} = ${typeof value === "number" ? value : JSON.stringify(value)}`);
    }
    const preview = window.deltadocsThemePreview?.currentValues ?? {};
    for (const [name, value] of Object.entries(preview)) if (value) add(`theme.palette.${name}`, value);
    for (const name of Object.keys(definitions)) {
      let value = settings[name];
      if (value === undefined) {
        if (name.endsWith("Tint")) {
          const property = name === "backgroundTint" ? "colored-bg-tint" : "colored-fg-tint";
          value = parseFloat(getComputedStyle(document.body).getPropertyValue(`--deltadocs-${property}`)) || 0;
        } else if (name === "diagramColors") {
          value = defaults.theme?.diagrams?.palette?.colors ?? [];
        } else value = defaultValue(name);
      }
      // An omitted border color follows text; "text" is not a config value.
      if (name === "borderColor" && value === "text") continue;
      if (name === "diagramColors" && !value.length) value = "inherit";
      add(configKeys[name], name.endsWith("Tint") ? Number(value) : value);
    }
    const toml = [...tables].map(([name, lines]) => `[${name}]\n${lines.join("\n")}`).join("\n\n") + "\n";
    if (output.textContent === toml) return;
    const fragment = document.createDocumentFragment();
    // Match the syntax classes used by the site's highlighted TOML fences.
    for (const line of toml.split(/(?<=\n)/)) {
      const tokens = line.match(/#[^\n]*|"(?:\\.|[^"\\])*"|[\w.-]+|[^\w"#]+/g) ?? [];
      const table = line.startsWith("[");
      let beforeEquals = true;
      for (const token of tokens) {
        const span = document.createElement("span");
        span.className = token.startsWith("#") ? "c1" : token.startsWith('"') ? "s2" : /^\d+$/.test(token) ? "mi" : /^[\w.-]+$/.test(token) ? (table ? "k" : beforeEquals ? "na" : "nb") : "p";
        span.textContent = token;
        fragment.append(span);
        if (token.includes("=")) beforeEquals = false;
      }
    }
    output.replaceChildren(fragment);
  }
  document.addEventListener("click", event => {
    if (event.target.closest("[data-playground-reset-all]")) {
      settings = {};
      save();
      window.deltadocsThemePreview?.reset();
      window.location.reload();
    }

  });
  document.addEventListener("deltadocs-preview-change", mount);
  new MutationObserver(mount).observe(document.documentElement, { attributes: true, attributeFilter: ["data-deltadocs-color-mode"] });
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
