// Zensical initializes this adapter and mounts the resulting SVG itself.
(() => {
  let options;
  let runtime;
  let globalConfig = JSON.parse(document.getElementById("deltadocs-diagrams")?.textContent ?? "{}");
  const diagramFamily = JSON.parse(document.getElementById("deltadocs-diagram-font")?.textContent ?? '"JetBrains Mono"');
  globalConfig.font = { family: diagramFamily, ...(typeof globalConfig.font === "string" ? { family: globalConfig.font } : globalConfig.font) };
  const defaultConfig = globalConfig;
  const paletteEntries = JSON.parse(document.getElementById("deltadocs-palette-entries")?.textContent ?? "[]");
  let diagramConfig, borderSize, borderRadius, diagramFont, diagramType;
  function mergeSettings(base = {}, override = {}) {
    const result = { ...base };
    for (const [key, value] of Object.entries(override)) {
      result[key] = value && typeof value === "object" && !Array.isArray(value)
        ? mergeSettings(base[key], value) : value;
    }
    return result;
  }
  let renderQueue = Promise.resolve();
  let themeRevision = 0;
  let refreshId = 0;
  const mountedDiagrams = new Map();
  const themeState = () => JSON.stringify([
    document.documentElement.dataset.deltadocsColorMode,
    document.body.getAttribute("data-md-color-scheme"),
    document.body.getAttribute("style"),
  ]);
  let activeTheme = themeState();
  function refreshDiagram(diagram) {
    const revision = themeRevision;
    const result = renderQueue.then(async () => {
      if (!diagram.root.isConnected || revision !== themeRevision) return;
      // Keep the existing SVG visible until its replacement is ready. IDs must
      // be unique because Mermaid uses them for generated styles and markers.
      const result = await renderDiagram(`${diagram.id}-theme-${refreshId++}`, diagram.source);
      if (!diagram.root.isConnected || revision !== themeRevision) return;
      diagram.root.innerHTML = result.svg;
      result.bindFunctions?.(diagram.root);
    });
    renderQueue = result.catch(error => console.error("Unable to refresh diagram colors", error));
  }
  const themeObserver = new MutationObserver(() => {
    const next = themeState();
    if (next === activeTheme) return;
    activeTheme = next;
    themeRevision++;
    for (const [root, diagram] of mountedDiagrams) {
      if (root.isConnected) refreshDiagram(diagram);
      else mountedDiagrams.delete(root);
    }
  });
  themeObserver.observe(document.documentElement, {
    attributes: true, attributeFilter: ["data-deltadocs-color-mode"],
  });
  themeObserver.observe(document.body, {
    attributes: true, attributeFilter: ["data-md-color-scheme", "style"],
  });
  function configure(source) {
    const scheme = document.body.getAttribute("data-md-color-scheme");
    const entry = paletteEntries.find(item => item.scheme === scheme);
    globalConfig = mergeSettings(defaultConfig, entry?.diagrams ?? {});
    // Ignore front matter, initialization directives, and comments when finding
    // the Mermaid keyword. Custom keys match that keyword exactly.
    const code = source.replace(/^\s*---\s*\r?\n[\s\S]*?\r?\n---\s*(?:\r?\n|$)/, "")
      .replace(/%%\{[\s\S]*?\}%%/g, "")
      .replace(/^\s*%%.*$/gm, "").trim();
    const type = code.match(/^[\w-]+/)?.[0];
    diagramType = type;
    const override = Object.hasOwn(globalConfig, type) ? globalConfig[type] : {};
    if (!override || typeof override !== "object" || Array.isArray(override)) {
      throw new TypeError(`diagrams.${type} must be a table`);
    }
    diagramConfig = { ...globalConfig, ...override };
    for (const key of ["palette", "border", "font", "themeVariables", "options"]) {
      if (override[key] !== undefined && (typeof override[key] !== "object" || override[key] === null || Array.isArray(override[key]))) {
        if (key !== "font" || typeof override[key] !== "string") throw new TypeError(`diagrams.${type}.${key} must be a table`);
      }
      if (key === "font" && typeof override[key] === "string") continue;
      const base = key === "font" && typeof globalConfig[key] === "string" ? { family: globalConfig[key] } : globalConfig[key];
      diagramConfig[key] = mergeSettings(base, override[key]);
    }
    if (override.palette && !override.palette.modes) delete diagramConfig.palette.modes;
    if (diagramConfig.palette?.modes) {
      const mode = document.documentElement.dataset.deltadocsColorMode ?? "dark";
      diagramConfig.palette = { ...diagramConfig.palette, ...diagramConfig.palette.modes[mode] };
    }
    for (const [key, value] of Object.entries({ diagrams: diagramConfig, palette: diagramConfig.palette ?? {}, border: diagramConfig.border ?? {} })) {
      if (!value || typeof value !== "object" || Array.isArray(value)) throw new TypeError(`${key} must be a table`);
    }
    borderSize = diagramConfig.border?.size ?? "0";
    if (typeof borderSize !== "string" || !borderSize.trim()
      || /^(inherit|initial|unset|revert|revert-layer)$/i.test(borderSize.trim())
      || !CSS.supports("stroke-width", borderSize)) {
      throw new TypeError("theme.style.diagram_border.size must be a non-negative CSS length string, such as 0.5px or 0.025rem");
    }
    borderRadius = diagramConfig.border?.radius ?? "0.2rem";
    if (typeof borderRadius !== "string" || !borderRadius.trim()
      || /^(inherit|initial|unset|revert|revert-layer|auto)$/i.test(borderRadius.trim())
      || !CSS.supports("rx", borderRadius)) {
      throw new TypeError("theme.style.diagram_border.radius must be a non-negative CSS length string");
    }
    // Continue accepting the original family-only string.
    diagramFont = typeof diagramConfig.font === "string"
      ? { family: diagramConfig.font } : diagramConfig.font ?? {};
    if (!diagramFont || typeof diagramFont !== "object" || Array.isArray(diagramFont)) {
      throw new TypeError("diagrams.font must be a table with family and size");
    }
    if (diagramFont.family !== undefined && (typeof diagramFont.family !== "string" || !diagramFont.family.trim())) {
      throw new TypeError("diagrams.font.family must be a non-empty font family string");
    }
    if (diagramFont.size !== undefined && (typeof diagramFont.size !== "number" || !Number.isFinite(diagramFont.size) || diagramFont.size <= 0)) {
      throw new TypeError("diagrams.font.size must be a positive number of pixels");
    }
  }
  function diagramFontSize() {
    return diagramFont.size ?? parseFloat(getComputedStyle(
      document.querySelector(".md-content__inner") ?? document.body,
    ).fontSize);
  }
  function resolveColor(value, styles, allowForeground = false) {
    if (typeof value !== "string") throw new TypeError("Diagram colors must be theme names or hex strings");
    const name = value.trim().toLowerCase();
    if (/^#(?:[0-9a-f]{3}|[0-9a-f]{4}|[0-9a-f]{6}|[0-9a-f]{8})$/.test(name)) {
      return name.length === 4 ? `#${[...name.slice(1)].map((c) => c + c).join("")}` : name;
    }
    const semantic = { background: "--deltadocs-page-color",
      primary: "--deltadocs-primary-color", accent: "--deltadocs-accent-color" };
    const property = allowForeground && semantic[name] ? semantic[name]
      : /^[a-z][a-z0-9_-]*$/.test(name) && styles.getPropertyValue(`--color-${name}`).trim()
        ? `--color-${name}` : null;
    if (!property) throw new TypeError(`Unknown diagram color: ${value}`);
    return styles.getPropertyValue(property).trim().toLowerCase();
  }
  const allSeriesProperties = ["dark-", "", "light-"].flatMap((shade) =>
    ["red", "green", "yellow", "blue", "purple", "aqua", "orange", "gray"]
      .map((name) => `--color-${shade}${name}`),
  );
  let seriesProperties = allSeriesProperties;

  function configuredSeries(styles) {
    const candidates = [
      "--deltadocs-primary-color",
      "--deltadocs-accent-color",
      ...allSeriesProperties,
    ];
    const config = diagramConfig.palette ?? {};
    if (config.strict !== undefined && typeof config.strict !== "boolean") {
      throw new TypeError("diagrams.palette.strict must be a boolean");
    }
    if (config.shades !== undefined && typeof config.shades !== "boolean") {
      throw new TypeError("diagrams.palette.shades must be a boolean");
    }
    if (config.colors !== undefined && !Array.isArray(config.colors)) {
      throw new TypeError("diagrams.palette.colors must be a list");
    }
    const custom = config.inherit
      ? [...new Set(candidates.slice(0, 2).map((property) => styles.getPropertyValue(property).trim().toLowerCase()))].filter(Boolean)
      : (config.colors ?? []).map((value) => resolveColor(value, styles));
    if (config.strict && !custom.length) throw new TypeError("Strict diagram colors require at least one value");
    // Generate variants from the actual configured colors, including hex.
    const shades = [];
    if (config.strict && config.shades) {
      const canvas = document.createElement("canvas");
      canvas.width = canvas.height = 1;
      const context = canvas.getContext("2d", { willReadFrequently: true });
      for (const target of [255, 0]) {
        for (const base of custom) {
          context.clearRect(0, 0, 1, 1);
          context.fillStyle = base;
          context.fillRect(0, 0, 1, 1);
          const channels = [...context.getImageData(0, 0, 1, 1).data].slice(0, 3);
          shades.push(`#${channels.map((channel) => Math.round(channel * .8 + target * .2)
            .toString(16).padStart(2, "0")).join("")}`);
        }
      }
    }
    const colors = [...new Set([
      ...custom,
      ...shades,
      ...(config.strict ? [] : candidates.map((property) => styles.getPropertyValue(property).trim().toLowerCase())),
    ])].filter(Boolean);
    return colors.map((shade, index) => {
      const property = `--deltadocs-diagram-color-${index}`;
      document.body.style.setProperty(property, shade);
      return property;
    });
  }

  const foreground = (color) => `color-mix(in srgb, ${color} var(--deltadocs-diagram-colored-fg-tint, var(--deltadocs-colored-fg-tint, 100%)), transparent)`;
  const background = (color, fallback = "15%") => `color-mix(in srgb, ${color} var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, ${fallback})), var(--deltadocs-page-color))`;

  function paletteVariables() {
    let styles = getComputedStyle(document.body);
    seriesProperties = configuredSeries(styles);
    styles = getComputedStyle(document.body);
    const tint = styles.getPropertyValue("--deltadocs-diagram-colored-bg-tint").trim()
      || styles.getPropertyValue("--deltadocs-colored-bg-tint").trim() || "15%";
    const foregroundTint = styles.getPropertyValue("--deltadocs-diagram-colored-fg-tint").trim()
      || styles.getPropertyValue("--deltadocs-colored-fg-tint").trim() || "100%";
    const pageColor = styles.getPropertyValue("--deltadocs-page-color").trim();
    const primary = styles.getPropertyValue(seriesProperties[0]).trim();
    const accent = diagramConfig.palette?.colors?.length
      ? resolveColor(diagramConfig.palette.colors[1] ?? diagramConfig.palette.colors[0], styles)
      : styles.getPropertyValue("--deltadocs-accent-color").trim();
    // Mermaid's color parser cannot read modern CSS color expressions.
    // Let the browser resolve them, then pass opaque hex colors to Mermaid.
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 1;
    const context = canvas.getContext("2d", { willReadFrequently: true });
    const color = (name, role) => {
      let value = name === "--md-default-bg-color" ? pageColor
        : ["--md-primary-fg-color", "--md-mermaid-node-fg-color", "--md-mermaid-node-bg-color"].includes(name) ? primary
          : ["--md-accent-fg-color", "--md-accent-fg-color--transparent", "--md-mermaid-sequence-note-bg-color"].includes(name) ? accent
            : styles.getPropertyValue(name).trim();
      const background = role === "background" || ["--md-mermaid-node-bg-color", "--md-accent-fg-color--transparent", "--md-mermaid-sequence-note-bg-color"].includes(name);
      const foregroundRole = ["--md-primary-fg-color", "--md-mermaid-node-fg-color", "--md-accent-fg-color"].includes(name) || seriesProperties.includes(name);
      if (background) value = `color-mix(in srgb, ${value} ${tint}, ${pageColor})`;
      else if (role === "foreground" || (role !== "raw" && foregroundRole)) value = `color-mix(in srgb, ${value} ${foregroundTint}, transparent)`;
      // Mermaid needs concrete colors. Composite translucent foregrounds over
      // the raw page color, never over another already tinted foreground.
      context.clearRect(0, 0, 1, 1);
      context.fillStyle = pageColor;
      context.fillRect(0, 0, 1, 1);
      context.fillStyle = value;
      context.fillRect(0, 0, 1, 1);
      return `#${[...context.getImageData(0, 0, 1, 1).data].slice(0, 3)
        .map((channel) => channel.toString(16).padStart(2, "0")).join("")}`;
    };
    const variables = {};
    const roles = [
      ["--md-primary-fg-color", "primaryBorderColor nodeBorder actorBorder personBorder activeTaskBorderColor todayLineColor"],
      [seriesProperties[1 % seriesProperties.length], "secondaryBorderColor"],
      ["--md-accent-fg-color", "activationBorderColor taskBorderColor critBorderColor"],
      ["--md-default-bg-color", "background"],
      ["--md-default-fg-color", "textColor titleColor nodeTextColor actorTextColor signalTextColor labelTextColor loopTextColor noteTextColor taskTextColor taskTextOutsideColor taskTextClickableColor pieTitleTextColor pieLegendTextColor stateLabelColor classText requirementTextColor relationLabelColor commitLabelColor tagLabelColor primaryTextColor secondaryTextColor tertiaryTextColor taskTextDarkColor taskTextLightColor pieSectionTextColor scaleLabelColor"],
      ["--md-default-fg-color--light", "lineColor defaultLinkColor signalColor actorLineColor gridColor transitionColor relationColor pieStrokeColor pieOuterStrokeColor"],
      ["--md-mermaid-node-bg-color", "mainBkg nodeBkg actorBkg labelBoxBkgColor noteBkgColor clusterBkg tertiaryColor stateBkg compositeBackground compositeTitleBackground altBackground edgeLabelBackground labelBackgroundColor requirementBackground relationLabelBackground commitLabelBackground tagLabelBackground attributeBackgroundColorOdd attributeBackgroundColorEven sectionBkgColor sectionBkgColor2 altSectionBkgColor doneTaskBkgColor excludeBkgColor"],
      ["--md-mermaid-node-fg-color", "tertiaryBorderColor noteBorderColor clusterBorder labelBoxBorderColor compositeBorder requirementBorderColor tagLabelBorder doneTaskBorderColor"],
    ];
    for (const [property, names] of roles) {
      for (const name of names.split(" ")) variables[name] = color(property, name.endsWith("Color") && /(?:line|link|stroke|border)/i.test(name) ? "foreground" : undefined);
    }
    Object.assign(variables, {
      primaryColor: color("--md-primary-fg-color", "background"),
      personBkg: color("--md-primary-fg-color", "background"),
      activeTaskBkgColor: color("--md-primary-fg-color", "background"),
      secondaryColor: color(seriesProperties[1 % seriesProperties.length], "background"),
      taskBkgColor: color("--md-accent-fg-color", "background"),
      critBkgColor: color("--md-accent-fg-color", "background"),
      // Modern state finish markers are generated paths using stateBorder.
      stateBorder: color("--md-default-fg-color"),
      innerEndBackground: color("--md-default-fg-color"),
      specialStateColor: color("--md-default-fg-color"),
      wardley: {
        backgroundColor: "transparent",
        axisColor: color("--md-default-fg-color--light", "foreground"),
        axisTextColor: color("--md-default-fg-color"),
        gridColor: color("--md-default-fg-color--lightest", "foreground"),
        componentFill: color("--md-primary-fg-color", "background"),
        componentStroke: color("--md-primary-fg-color"),
        componentLabelColor: color("--md-default-fg-color"),
        linkStroke: color("--md-default-fg-color--light", "foreground"),
        evolutionStroke: color("--md-accent-fg-color"),
        annotationStroke: color("--md-accent-fg-color"),
        annotationTextColor: color("--md-default-fg-color"),
        annotationFill: color("--md-mermaid-sequence-note-bg-color"),
      },
      noteBkgColor: color("--md-accent-fg-color--transparent"),
      noteBorderColor: color("--md-accent-fg-color"),
      noteTextColor: color("--md-default-fg-color"),
    });
    const series = seriesProperties.map(color);
    for (const [index, type] of ["Ui", "Command", "Event", "Processor", "ReadModel"].entries()) {
      const shade = series[index % series.length];
      variables[`em${type}Fill`] = color(seriesProperties[index % seriesProperties.length], "background");
      variables[`em${type}Stroke`] = shade;
    }
    for (let i = 0; i < Math.max(24, series.length); i++) {
      const shade = color(seriesProperties[i % seriesProperties.length], "background");
      variables[`pie${i + 1}`] = shade;
      variables[`cScale${i}`] = shade;
      variables[`cScalePeer${i}`] = shade;
      variables[`cScaleLabel${i}`] = color("--md-default-fg-color");
      variables[`git${i}`] = shade;
      variables[`gitInv${i}`] = shade;
      variables[`gitBranchLabel${i}`] = color("--md-default-fg-color");
      variables[`fillType${i}`] = shade;
    }
    return variables;
  }
  const gruvboxStyles = `
    svg, svg text, svg tspan, svg foreignObject * {
      font-family: var(--md-text-font-family) !important;
    }

    svg .taskText, svg .taskTextOutsideLeft, svg .taskTextOutsideRight,
    svg text.task, svg text.legend, svg text.commit-label {
      fill: var(--md-mermaid-label-fg-color) !important;
    }

    svg rect.task, svg rect.journey-section,
    svg .timeline-node .node-bkg, svg .commit-label-bkg {
      fill: var(--md-mermaid-node-bg-color) !important;
      stroke: var(--md-mermaid-node-fg-color);
    }
  `;

  // Keep titles outside the SVG so scaling a wide diagram does not shrink them.
  function themeTitle(result) {
    // Mermaid's foreignObject labels contain HTML, including unclosed <br> tags.
    const template = document.createElement("template");
    template.innerHTML = result.svg;
    const diagram = template.content;
    const svg = diagram.querySelector("svg");
    const paletteStyles = getComputedStyle(document.body);
    for (const property of seriesProperties) {
      svg.style.setProperty(property, paletteStyles.getPropertyValue(property).trim());
    }
    if (diagramConfig.palette?.colors?.length) {
      svg.style.setProperty("--deltadocs-primary-color", `var(${seriesProperties[0]})`);
      svg.style.setProperty("--deltadocs-accent-color", resolveColor(
        diagramConfig.palette.colors[1] ?? diagramConfig.palette.colors[0], getComputedStyle(document.body),
      ));
    }
    if (diagramFont.family) svg.style.setProperty("--md-text-font-family", diagramFont.family);
    const borderName = diagramConfig.border?.color;
    // Older preview processes can still serialize the former internal default.
    // Python validation rejects explicit color="foreground" in current configs.
    const followsText = borderName === undefined || borderName === "foreground";
    const resolvedBorder = followsText
      ? getComputedStyle(document.body).getPropertyValue("--md-default-fg-color").trim()
      : resolveColor(borderName, getComputedStyle(document.body), true);
    const borderColor = followsText ? resolvedBorder : foreground(resolvedBorder);
    const cynefinColors = new Map();
    for (const region of svg.querySelectorAll(".cynefinDomain, .cynefinConfusion")) {
      cynefinColors.set(region.getAttribute("fill"), seriesProperties[cynefinColors.size % seriesProperties.length]);
    }
    for (const shape of svg.querySelectorAll(".cynefinDomain, .cynefinConfusion, .cynefinItem, .cynefinItemOverflow")) {
      const property = cynefinColors.get(shape.getAttribute("fill")) ?? seriesProperties[0];
      shape.style.setProperty("--deltadocs-cynefin-color", `var(${property})`);
    }
    svg.querySelectorAll(".ishikawa-label-group").forEach((group, index) => {
      group.style.setProperty("--deltadocs-ishikawa-color", `var(${seriesProperties[index % seriesProperties.length]})`);
    });
    if (svg.querySelector(".venn-circle")) {
      svg.classList.add("deltadocs-venn");
      const colors = new Map();
      const outlines = document.createElementNS("http://www.w3.org/2000/svg", "g");
      outlines.classList.add("deltadocs-venn-outlines");
      const labels = document.createElementNS("http://www.w3.org/2000/svg", "g");
      const circles = [...svg.querySelectorAll(".venn-circle")];
      circles.forEach((group, index) => {
        const shade = `var(${seriesProperties[index % seriesProperties.length]})`;
        colors.set(group.getAttribute("data-venn-sets"), shade);
        const path = group.querySelector("path");
        if (!path) return;
        path.style.setProperty("fill", `color-mix(in srgb, ${shade} var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color))`, "important");
        path.style.setProperty("fill-opacity", "1", "important");
        path.style.setProperty("stroke", "none", "important");
        const outline = path.cloneNode(true);
        outline.style.setProperty("fill", "none", "important");
        outline.style.setProperty("stroke", foreground(shade), "important");
        outline.style.setProperty("stroke-width", "1px", "important");
        outline.style.setProperty("stroke-opacity", "1", "important");
        outlines.append(outline);
      });
      for (const group of svg.querySelectorAll(".venn-intersection")) {
        const shades = group.getAttribute("data-venn-sets")?.split("_").map((key) => colors.get(key)).filter(Boolean) ?? [];
        if (!shades.length) continue;
        const blend = shades.reduce((mix, shade, index) => index
          ? `color-mix(in srgb, ${mix} ${100 * index / (index + 1)}%, ${shade})` : shade, "");
        const path = group.querySelector("path");
        path?.style.setProperty("fill", `color-mix(in srgb, ${blend} var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color))`, "important");
        path?.style.setProperty("fill-opacity", "1", "important");
        path?.style.setProperty("stroke", "none", "important");
      }
      const layer = circles[0].parentElement;
      for (const label of layer.querySelectorAll("text, foreignObject")) labels.append(label);
      layer.append(outlines, labels);
    }
    if (svg.querySelector(".treemapLeaf")) {
      svg.classList.add("deltadocs-treemap");
      const colors = new Map();
      for (const rect of svg.querySelectorAll("rect.treemapSection, rect.treemapLeaf")) {
        if (rect.style.display === "none") continue;
        const fill = rect.getAttribute("fill");
        if (!colors.has(fill)) colors.set(fill, seriesProperties[colors.size % seriesProperties.length]);
        rect.style.setProperty("--deltadocs-treemap-color", `var(${colors.get(fill)})`);
      }
    }
    if (svg.getAttribute("aria-roledescription") === "packet") {
      svg.classList.add("deltadocs-packet");
      svg.style.setProperty("--deltadocs-diagram-font-size", `${diagramFontSize()}px`);
      const title = svg.querySelector(".packetTitle");
      if (title?.textContent.trim()) title.classList.add("diagramTitleText");
      else title?.remove();
      const [x, y, width, height] = svg.getAttribute("viewBox").split(/\s+/).map(Number);
      svg.setAttribute("viewBox", `${x - 8} ${y - 8} ${width + 16} ${height + 16}`);
      svg.setAttribute("width", width + 16);
      svg.setAttribute("height", height + 16);
      svg.style.removeProperty("max-width");
    }
    if (svg.getAttribute("aria-roledescription") === "xychart") {
      svg.classList.add("deltadocs-xychart");
      svg.style.setProperty("--deltadocs-diagram-font-size", `${diagramFontSize()}px`);
      const title = svg.querySelector(".chart-title text");
      title?.classList.add("diagramTitleText");
      svg.querySelector(".main > rect.background")?.remove();
      svg.querySelectorAll(".plot > g").forEach((plot, index) => {
        plot.style.setProperty("--deltadocs-plot-color", `var(${seriesProperties[index % seriesProperties.length]})`);
      });
      const [x, y, width, height] = svg.getAttribute("viewBox").split(/\s+/).map(Number);
      const top = title ? title.transform.baseVal.consolidate().matrix.f + Number(title.getAttribute("font-size")) / 2 + 4 : y;
      svg.setAttribute("viewBox", `${x - 8} ${top} ${width + 16} ${y + height - top + 8}`);
      svg.setAttribute("width", width + 16);
      svg.setAttribute("height", y + height - top + 8);
      svg.style.removeProperty("max-width");
    }
    if (svg.getAttribute("aria-roledescription") === "sankey") {
      svg.classList.add("deltadocs-sankey");
      svg.style.setProperty("--deltadocs-diagram-font-size", `${diagramFontSize()}px`);
      const colors = new Map();
      svg.querySelectorAll(".nodes .node rect").forEach((rect, index) => {
        const property = seriesProperties[index % seriesProperties.length];
        colors.set(rect.getAttribute("fill"), property);
        rect.style.setProperty("fill", `color-mix(in srgb, var(${property}) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color))`, "important");
        rect.style.setProperty("stroke", foreground(`var(${property})`), "important");
      });
      for (const stop of svg.querySelectorAll("linearGradient stop")) {
        const property = colors.get(stop.getAttribute("stop-color")) ?? seriesProperties[0];
        stop.setAttribute("stop-color", `color-mix(in srgb, var(${property}) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 25%)), var(--deltadocs-page-color))`);
      }
      for (const link of svg.querySelectorAll(".link path")) {
        const property = colors.get(link.getAttribute("stroke"));
        if (property) link.setAttribute("stroke", foreground(`var(${property})`));
      }
      const links = svg.querySelector(".links");
      const nodes = svg.querySelector(".nodes");
      if (links && nodes) nodes.before(links);
      const labels = svg.querySelector(".node-labels");
      if (labels) svg.append(labels);
      const [x, y, width, height] = svg.getAttribute("viewBox").split(/\s+/).map(Number);
      svg.setAttribute("viewBox", `${x - 8} ${y - 8} ${width + 16} ${height + 16}`);
      svg.setAttribute("width", width + 16);
      svg.setAttribute("height", height + 16);
      svg.style.removeProperty("max-width");
    }
    if (svg.getAttribute("aria-roledescription") === "timeline") {
      svg.classList.add("deltadocs-timeline");
      for (const node of svg.querySelectorAll(".timeline-node")) {
        const underline = node.querySelector('line[class^="node-line"]');
        const background = node.querySelector("path.node-bkg");
        if (!underline || !background) continue;
        const rect = document.createElementNS("http://www.w3.org/2000/svg", "rect");
        for (const [name, value] of Object.entries({
          x: underline.getAttribute("x1"), y: 0,
          width: Number(underline.getAttribute("x2")) - Number(underline.getAttribute("x1")),
          height: underline.getAttribute("y1"), class: "node-bkg",
        })) rect.setAttribute(name, value);
        background.replaceWith(rect);
        underline.remove();
      }
      const tasks = [...svg.querySelectorAll(".taskWrapper")];
      const horizontal = [...svg.querySelectorAll(".lineWrapper line")].find(
        (line) => line.getAttribute("y1") === line.getAttribute("y2"),
      );
      if (tasks.length && horizontal) {
        const bounds = [...svg.querySelectorAll(".timeline-node")].map((node) => {
          const matrix = node.parentElement.transform.baseVal.consolidate().matrix;
          const rect = node.querySelector("rect.node-bkg");
          return { x: matrix.e, y: matrix.f, right: matrix.e + Number(rect.getAttribute("width")) };
        });
        const left = Math.min(...bounds.map((box) => box.x)) - 24;
        const right = Math.max(...bounds.map((box) => box.right)) + 24;
        const top = Math.min(...bounds.map((box) => box.y)) - 16;
        const bottom = Math.max(...[...svg.querySelectorAll(".lineWrapper line")].map((line) => Number(line.getAttribute("y2")))) + 16;
        horizontal.setAttribute("x1", left);
        horizontal.setAttribute("x2", right);
        svg.setAttribute("viewBox", `${left - 16} ${top} ${right - left + 32} ${bottom - top}`);
        svg.setAttribute("width", right - left + 32);
        svg.setAttribute("height", bottom - top);
        svg.style.removeProperty("max-width");
      }
      svg.querySelector("marker")?.setAttribute("refX", "6");
    }
    if (svg.getAttribute("aria-roledescription") === "mindmap") {
      svg.classList.add("deltadocs-mindmap");
      for (const node of svg.querySelectorAll(".mindmap-node")) {
        const underline = node.querySelector(':scope > line[class^="node-line"]');
        const background = node.querySelector(":scope > path.node-bkg");
        if (!underline || !background) continue;
        const left = Number(underline.getAttribute("x1"));
        const right = Number(underline.getAttribute("x2"));
        const bottom = Number(underline.getAttribute("y1"));
        const rect = document.createElementNS("http://www.w3.org/2000/svg", "rect");
        for (const [name, value] of Object.entries({
          x: left, y: -bottom, width: right - left, height: bottom * 2,
          class: "node-bkg",
        })) rect.setAttribute(name, value);
        background.replaceWith(rect);
        underline.remove();
      }
    }
    if (svg.getAttribute("aria-roledescription") === "c4") {
      svg.classList.add("deltadocs-c4");
      svg.style.setProperty("--deltadocs-diagram-font-size", `${diagramFontSize()}px`);
      svg.querySelector(":scope > text")?.classList.add("diagramTitleText");
      const [x, y, width, height] = svg.getAttribute("viewBox").split(/\s+/).map(Number);
      const tops = [...svg.querySelectorAll(".c4-shape .label-container rect, .c4-shape .label-container circle")].map((shape) => {
        const circle = shape.tagName === "circle";
        let point = new DOMPoint(
          Number(shape.getAttribute(circle ? "cx" : "x")),
          Number(shape.getAttribute(circle ? "cy" : "y")) - (circle ? Number(shape.getAttribute("r")) : 0),
        );
        for (let element = shape; element && element !== svg; element = element.parentElement) {
          const matrix = element.transform?.baseVal.consolidate()?.matrix;
          if (matrix) point = point.matrixTransform(matrix);
        }
        return point.y;
      });
      const top = tops.length ? Math.max(y, Math.min(...tops) - 24) : y;
      const nextHeight = y + height - top;
      svg.setAttribute("viewBox", `${x} ${top} ${width} ${nextHeight}`);
      svg.setAttribute("width", width);
      svg.setAttribute("height", nextHeight);
      svg.style.removeProperty("max-width");
      // C4 emits inline !important defaults that otherwise override the palette.
      for (const element of svg.querySelectorAll("[style]")) {
        for (const property of ["fill", "stroke", "color", "rx", "ry"]) {
          element.style.removeProperty(property);
        }
      }
      // Measure rendered geometry so labels center on straight and curved links.
      const measurement = document.createElement("div");
      measurement.style.cssText = "position:fixed;visibility:hidden;pointer-events:none";
      document.body.append(measurement);
      measurement.append(svg);
      try {
        for (const edge of svg.querySelectorAll("line[marker-end], path[marker-end], line[marker-start], path[marker-start]")) {
          const label = edge.nextElementSibling;
          if (!label?.matches("text")) continue;
          const center = edge.getPointAtLength(edge.getTotalLength() / 2);
          const bounds = label.getBBox();
          label.classList.add("deltadocs-c4-edge-label");
          label.setAttribute("transform", `translate(${center.x - bounds.x - bounds.width / 2}, ${center.y - bounds.y - bounds.height - 6})`);
        }
      } finally {
        diagram.append(svg);
        measurement.remove();
      }
    }
    if (svg.getAttribute("aria-roledescription") === "quadrantChart") {
      svg.classList.add("deltadocs-quadrant");
      const cells = [...svg.querySelectorAll(".quadrant rect")];
      const border = svg.querySelector(".border");
      if (cells.length && border) {
        const left = Math.min(...cells.map((cell) => Number(cell.getAttribute("x"))));
        const top = Math.min(...cells.map((cell) => Number(cell.getAttribute("y"))));
        const right = Math.max(...cells.map((cell) => Number(cell.getAttribute("x")) + Number(cell.getAttribute("width"))));
        const bottom = Math.max(...cells.map((cell) => Number(cell.getAttribute("y")) + Number(cell.getAttribute("height"))));
        border.replaceChildren();
        for (const [tag, attributes] of [
          ["rect", { x: left, y: top, width: right - left, height: bottom - top }],
          ["line", { x1: (left + right) / 2, y1: top, x2: (left + right) / 2, y2: bottom }],
          ["line", { x1: left, y1: (top + bottom) / 2, x2: right, y2: (top + bottom) / 2 }],
        ]) {
          const element = document.createElementNS("http://www.w3.org/2000/svg", tag);
          for (const [name, value] of Object.entries(attributes)) element.setAttribute(name, value);
          border.append(element);
        }
        cells.forEach((cell) => cell.remove());
      }
    }
    if (svg.getAttribute("aria-roledescription") === "pie") {
      const circle = svg.querySelector(".pieOuterCircle");
      if (circle) {
        let center = new DOMPoint(Number(circle.getAttribute("cx")), Number(circle.getAttribute("cy")));
        for (let element = circle; element && element !== svg; element = element.parentElement) {
          const matrix = element.transform?.baseVal.consolidate()?.matrix;
          if (matrix) center = center.matrixTransform(matrix);
        }
        const [x, y, width, height] = svg.getAttribute("viewBox").split(/\s+/).map(Number);
        // Keep the full legend while centering the pie beneath its heading.
        const extent = Math.max(center.x - x, x + width - center.x);
        svg.setAttribute("viewBox", `${center.x - extent} ${y} ${extent * 2} ${height}`);
        if (svg.getAttribute("width") !== "100%") svg.setAttribute("width", extent * 2);
      }
    }
    if (svg.getAttribute("aria-roledescription") === "gantt") {
      svg.classList.add("deltadocs-gantt");
      svg.style.setProperty("--deltadocs-diagram-font-size", `${diagramFontSize()}px`);
    }
    let legend;
    if (svg.getAttribute("aria-roledescription") === "journey") {
      legend = document.createElement("ul");
      legend.className = "deltadocs-journey-users";
      legend.setAttribute("aria-label", "Users");
      for (const marker of svg.querySelectorAll(':scope > circle[class^="actor-"]')) {
        const label = marker.nextElementSibling;
        if (!label?.matches("text.legend")) continue;
        const index = Number(marker.getAttribute("class").match(/actor-(\d+)/)[1]);
        const item = document.createElement("li");
        const swatch = document.createElement("span");
        swatch.setAttribute("aria-hidden", "true");
        swatch.style.backgroundColor = background(`var(${seriesProperties[index % seriesProperties.length]})`);
        item.append(swatch, document.createTextNode(label.textContent));
        legend.append(item);
        marker.remove();
        label.remove();
      }
      const arrow = diagram.querySelector("line[marker-end]");
      const tasks = [...diagram.querySelectorAll("rect.task")];
      if (arrow && tasks.length) {
        arrow.classList.add("deltadocs-journey-arrow");
        arrow.setAttribute("x1", Math.min(...tasks.map((task) => Number(task.getAttribute("x")))));
        arrow.setAttribute("x2", Math.max(...tasks.map((task) =>
          Number(task.getAttribute("x")) + Number(task.getAttribute("width")),
        )));
        diagram.querySelector("marker")?.setAttribute("refX", "6");
        // Remove the space Mermaid reserved for the original left-hand legend.
        const [x, y, width, height] = svg.getAttribute("viewBox").split(/\s+/).map(Number);
        const left = Number(arrow.getAttribute("x1")) - 12;
        const sections = [...diagram.querySelectorAll("rect.journey-section")];
        const top = Math.min(...sections.map((section) => Number(section.getAttribute("y")))) - 12;
        if (Number.isFinite(top)) {
          const nextWidth = x + width - left;
          const nextHeight = y + height - top;
          svg.setAttribute("viewBox", `${left} ${top} ${nextWidth} ${nextHeight}`);
          svg.setAttribute("width", nextWidth);
          svg.setAttribute("height", nextHeight);
        }
      }
    }
    // Class diagrams draw rectangular boxes as paths, which ignore CSS rx/ry.
    // Replace only their rectangular outlines; retain labels and dividers.
    if (svg.getAttribute("aria-roledescription") === "classDiagram") {
      for (const outline of diagram.querySelectorAll(".node > .outer-path")) {
        const path = outline.querySelector('path[fill]:not([fill="none"])');
        const data = path?.getAttribute("d") ?? "";
        const number = /-?\d*\.?\d+(?:e[+-]?\d+)?/gi;
        if (data.replace(number, "").replace(/\s/g, "") !== "MLLL") continue;
        const [x1, y1, x2, y2, x3, y3, x4, y4] = data.match(number).map(Number);
        if (y1 !== y2 || x2 !== x3 || y3 !== y4 || x4 !== x1) continue;
        const rect = document.createElementNS("http://www.w3.org/2000/svg", "rect");
        const border = outline.querySelector('path[stroke]:not([stroke="none"])');
        const attributes = {
          x: Math.min(x1, x2), y: Math.min(y1, y3),
          width: Math.abs(x2 - x1), height: Math.abs(y3 - y1),
          fill: path.getAttribute("fill"),
          stroke: border?.getAttribute("stroke") ?? "var(--md-primary-fg-color)",
          "stroke-width": border?.getAttribute("stroke-width") ?? "1",
        };
        for (const [name, value] of Object.entries(attributes)) rect.setAttribute(name, value);
        outline.replaceChildren(rect);
      }
    }
    const styles = getComputedStyle(document.body);
    const nodeFill = styles.getPropertyValue("--md-mermaid-node-bg-color").trim();
    const noteFill = styles.getPropertyValue("--md-accent-fg-color--transparent").trim();
    for (const element of diagram.querySelectorAll("[fill]")) {
      const fill = element.getAttribute("fill");
      if (fill === nodeFill) element.setAttribute("fill", "var(--md-mermaid-node-bg-color)");
      else if (fill === noteFill) element.setAttribute("fill", "var(--md-mermaid-sequence-note-bg-color)");
    }
    // Mermaid's built-in pie scale repeats after 12 colors.
    // Assign slices and matching legend swatches from the full theme palette.
    for (const selector of [".pieCircle", ".legend rect"]) {
      diagram.querySelectorAll(selector).forEach((element, index) => {
        const shade = `var(${seriesProperties[index % seriesProperties.length]})`;
        element.style.setProperty("fill", `color-mix(in srgb, ${shade} var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color))`, "important");
        element.style.setProperty("stroke", foreground(shade));
      });
    }
    // Apply configured element outlines without hiding connection lines.
    for (const shape of svg.querySelectorAll([
      "rect", "circle", "ellipse", "polygon",
      ".node .outer-path path", ".node-bkg", ".label-container path",
      ".deltadocs-venn-outlines path", ".pieCircle",
      ".cynefinDomain", ".cynefinConfusion", ".cynefinItem", ".cynefinItemOverflow",
      ".ishikawa-head", ".ishikawa-label-box", ".deltadocs-comment path",
    ].join(", "))) {
      if (shape.closest("defs, marker, symbol, svg svg")) continue;
      const gitCommit = svg.getAttribute("aria-roledescription") === "gitGraph"
        && [...shape.classList].some((name) => /^commit\d+$/.test(name));
      const mainElement = (shape.matches([
        ".node :is(rect, circle, ellipse, polygon)", ".node .outer-path path",
        "rect.actor", "rect.note", "rect.task", ".packetBlock",
        ".mindmap-node .node-bkg", ".timeline-node .node-bkg",
        ".c4-shape .label-container", ".c4-shape .label-container *",
        ".wardley-node :is(rect, circle, polygon)", ".em-box rect",
        ".nodes .node rect", '[class^="bar-plot-"] rect',
        "rect.treemapLeaf", ".pieCircle", ".deltadocs-venn-outlines path",
        ".cynefinDomain", ".cynefinConfusion", ".cynefinItem", ".cynefinItemOverflow",
        ".ishikawa-head", ".ishikawa-label-box", ".deltadocs-comment path",
      ].join(", ")) || gitCommit) && !shape.closest(".label, .cluster-label")
        && !shape.matches('.state-start, .state-end')
        && !shape.closest('.node[id*="_end-"], .node[id*="-state-end"]');
      const fillOnlyPath = shape.matches('path[stroke="none"]') && !shape.closest(".deltadocs-venn-outlines");
      shape.style.setProperty("stroke-width", mainElement && !fillOnlyPath ? borderSize : "0", "important");
      if (mainElement && shape.matches("rect")) {
        shape.style.setProperty("rx", borderRadius, "important");
        shape.style.setProperty("ry", borderRadius, "important");
      }
      if (mainElement && !fillOnlyPath) {
        shape.style.setProperty("stroke", borderColor, "important");
        shape.style.setProperty("vector-effect", "non-scaling-stroke");
      }

    }
    // Keep Wardley node colors solid, including sourcing-strategy symbols.
    for (const shape of svg.querySelectorAll(".wardley-node :is(circle, rect, polygon)")) {
      const fill = shape.getAttribute("fill");
      if (fill) shape.style.setProperty("fill", fill, "important");
    }
    // Agentflow containers share the transparent dashed section styling.
    if (diagramType === "agentflow") {
      for (const shape of svg.querySelectorAll(".cluster > rect, .cluster > g:first-child > path")) {
        shape.style.setProperty("fill", "none", "important");
        shape.style.setProperty("stroke", "var(--md-primary-fg-color)", "important");
        shape.style.setProperty("stroke-width", "1px", "important");
        shape.style.setProperty("stroke-dasharray", "6 4", "important");
        shape.style.setProperty("vector-effect", "non-scaling-stroke");
      }
    }
    // Event Modeling containers match Kanban's transparent dashed panels.
    for (const box of svg.querySelectorAll(".em-swimlane > rect")) {
      box.style.setProperty("fill", "none", "important");
      const top = Number(box.getAttribute("y"));
      const bottom = top + Number(box.getAttribute("height"));
      const content = [...svg.querySelectorAll(".em-box > rect")].find((item) => {
        const center = Number(item.getAttribute("y")) + Number(item.getAttribute("height")) / 2;
        return center >= top && center <= bottom;
      });
      box.style.setProperty("stroke", content?.getAttribute("stroke") ?? "var(--md-primary-fg-color)", "important");
      box.style.setProperty("stroke-width", "1px", "important");
      box.style.setProperty("stroke-dasharray", "6 4", "important");
      box.style.setProperty("vector-effect", "non-scaling-stroke");
    }
    // Treemap sections use transparent dashed containers around their tiles.
    for (const section of svg.querySelectorAll("rect.treemapSection")) {
      section.style.setProperty("fill", "none", "important");
      section.style.setProperty("stroke", foreground("var(--deltadocs-treemap-color, var(--deltadocs-primary-color))"), "important");
      section.style.setProperty("stroke-width", "1px", "important");
      section.style.setProperty("stroke-dasharray", "6 4", "important");
      section.style.setProperty("vector-effect", "non-scaling-stroke");
      const group = section.parentElement;
      const header = group.querySelector(":scope > rect.treemapSectionHeader");
      const padding = 10;
      const headerHeight = Number(header?.getAttribute("height") ?? 25) + padding;
      const width = Number(section.getAttribute("width"));
      const label = group.querySelector(":scope > .treemapSectionLabel");
      const value = group.querySelector(":scope > .treemapSectionValue");
      if (label) {
        label.setAttribute("x", padding);
        label.setAttribute("y", headerHeight / 2);
        const clipId = label.getAttribute("clip-path")?.match(/#([^)'"\s]+)/)?.[1];
        const clip = [...svg.querySelectorAll("clipPath")].find((item) => item.id === clipId)?.querySelector("rect");
        if (clip) {
          clip.setAttribute("x", padding);
          clip.setAttribute("width", Math.max(0, width - padding * 2));
          clip.setAttribute("height", headerHeight);
        }
      }
      if (value) {
        value.setAttribute("x", width - padding);
        value.setAttribute("y", headerHeight / 2);
      }
    }
    if (svg.classList.contains("deltadocs-treemap")) {
      const measurement = document.createElement("div");
      measurement.style.cssText = "position:fixed;visibility:hidden;pointer-events:none";
      document.body.append(measurement);
      measurement.append(svg);
      try {
        for (const section of svg.querySelectorAll("rect.treemapSection")) {
          if (section.style.display === "none") continue;
          const group = section.parentElement;
          const label = group.querySelector(":scope > .treemapSectionLabel");
          if (!label) continue;
          const width = Number(section.getAttribute("width"));
          const height = Number(section.getAttribute("height"));
          const value = group.querySelector(":scope > .treemapSectionValue");
          const valueWidth = value?.getBBox().width ?? 0;
          const available = Math.max(1, width - 20 - (valueWidth ? valueWidth + 10 : 0));
          const foreign = document.createElementNS("http://www.w3.org/2000/svg", "foreignObject");
          foreign.setAttribute("x", "10");
          foreign.setAttribute("y", "10");
          foreign.setAttribute("width", available);
          foreign.setAttribute("height", Math.max(1, height - 20));
          const text = document.createElementNS("http://www.w3.org/1999/xhtml", "div");
          text.textContent = label.textContent;
          text.style.cssText = "white-space:normal;overflow-wrap:anywhere;line-height:1.3;font-weight:bold;color:var(--md-default-fg-color);font-family:var(--md-text-font-family)";
          text.style.fontSize = `${diagramFontSize()}px`;
          foreign.append(text);
          label.replaceWith(foreign);
          const headerHeight = Math.min(height - 10, Math.max(35, text.getBoundingClientRect().height + 20));
          foreign.setAttribute("height", Math.max(1, headerHeight - 20));
          if (value) value.setAttribute("y", 10 + diagramFontSize() * .65);
          const offset = group.transform.baseVal.consolidate()?.matrix;
          const left = offset?.e ?? 0;
          const top = offset?.f ?? 0;
          // Refit leaf content into the remaining section area when the header grows.
          if (headerHeight <= 35) continue;
          const scale = Math.max(0, height - headerHeight - 10) / Math.max(1, height - 45);
          for (const leaf of svg.querySelectorAll(".treemapLeafGroup")) {
            const matrix = leaf.transform.baseVal.consolidate()?.matrix;
            const rect = leaf.querySelector("rect.treemapLeaf");
            if (!matrix || !rect) continue;
            const w = Number(rect.getAttribute("width"));
            const h = Number(rect.getAttribute("height"));
            if (matrix.e < left || matrix.e + w > left + width + 1
              || matrix.f < top + 35 || matrix.f + h > top + height + 1) continue;
            const y = top + headerHeight + (matrix.f - top - 35) * scale;
            leaf.setAttribute("transform", `translate(${matrix.e}, ${y})`);
            rect.setAttribute("height", h * scale);
          }
        }
        for (const leaf of svg.querySelectorAll(".treemapLeafGroup")) {
          const rect = leaf.querySelector("rect.treemapLeaf");
          const label = leaf.querySelector("text.treemapLabel");
          const value = leaf.querySelector("text.treemapValue");
          if (!rect || !label) continue;
          const foreign = document.createElementNS("http://www.w3.org/2000/svg", "foreignObject");
          foreign.setAttribute("x", "10");
          foreign.setAttribute("y", "10");
          foreign.setAttribute("width", Math.max(0, Number(rect.getAttribute("width")) - 20));
          foreign.setAttribute("height", Math.max(0, Number(rect.getAttribute("height")) - 20));
          const content = document.createElementNS("http://www.w3.org/1999/xhtml", "div");
          content.style.cssText = "display:flex;flex-direction:column;justify-content:center;align-items:center;gap:.3em;width:100%;height:100%;text-align:center;white-space:normal;overflow-wrap:anywhere;line-height:1.3;color:var(--md-default-fg-color);font-family:var(--md-text-font-family)";
          content.style.fontSize = `${diagramFontSize()}px`;
          for (const original of [label, value].filter(Boolean)) {
            const text = document.createElementNS("http://www.w3.org/1999/xhtml", "div");
            text.style.cssText = "max-width:100%;min-width:0;flex-shrink:0";
            text.textContent = original.textContent;
            content.append(text);
            original.remove();
          }
          foreign.append(content);
          leaf.append(foreign);
        }
      } finally {
        diagram.append(svg);
        measurement.remove();
      }
    }
    // Radar grids and series outlines are chart lines, not element borders.
    for (const line of svg.querySelectorAll(".radarGraticule, .radarAxisLine, [class^='radarCurve-']")) {
      line.style.removeProperty("stroke-width");
      line.style.removeProperty("stroke");
    }
    // Draw only radial separators: stroking slices also outlines the perimeter.
    const pieSlices = [...svg.querySelectorAll(".pieCircle")];
    const separatorLayers = new Map();
    if (pieSlices.length > 1) for (const slice of pieSlices) {
      const start = slice.getAttribute("d")?.match(/^M\s*([-+\d.eE]+)[,\s]+([-+\d.eE]+)/);
      if (!start) continue;
      const parent = slice.parentElement;
      let layer = separatorLayers.get(parent);
      if (!layer) {
        layer = document.createElementNS("http://www.w3.org/2000/svg", "g");
        layer.classList.add("deltadocs-pie-separators");
        separatorLayers.set(parent, layer);
      }
      const line = document.createElementNS("http://www.w3.org/2000/svg", "line");
      for (const [name, value] of Object.entries({ x1: 0, y1: 0, x2: start[1], y2: start[2] })) line.setAttribute(name, value);
      if (slice.hasAttribute("transform")) line.setAttribute("transform", slice.getAttribute("transform"));
      line.style.setProperty("stroke", foreground("var(--md-default-fg-color)"), "important");
      line.style.setProperty("stroke-width", diagramConfig.border?.size && diagramConfig.border.size !== "0" ? borderSize : "1px", "important");
      line.style.setProperty("vector-effect", "non-scaling-stroke");
      layer.append(line);
    }
    for (const [parent, layer] of separatorLayers) {
      parent.insertBefore(layer, parent.querySelector(":scope > text, :scope > foreignObject"));
    }
    // State finish markers use nested generated paths rather than state-end
    // circles. Override their inline fills as well as Mermaid's node styles.
    for (const shape of svg.querySelectorAll(
      'svg[aria-roledescription="stateDiagram"] .node:is([id*="-state-end"], [id*="_end-"]) :is(path, circle)',
    )) {
      if (shape.getAttribute("fill") === "none") continue;
      shape.style.setProperty("fill", "var(--md-default-fg-color)", "important");
      shape.style.setProperty("stroke", foreground("var(--md-default-fg-color)"), "important");
    }
    // Kanban column boundaries are separate from configurable card borders.
    if (svg.getAttribute("aria-roledescription") === "kanban") {
      for (const background of svg.querySelectorAll(".cluster > rect, .cluster > g:first-child > path[fill]:not([fill='none'])")) {
        background.style.setProperty("fill", "none", "important");
      }
      for (const column of svg.querySelectorAll(".cluster > rect, .cluster > g:first-child > path[stroke]:not([stroke='none'])")) {
        column.style.setProperty("stroke", "var(--md-primary-fg-color)", "important");
        column.style.setProperty("stroke-width", "1px", "important");
        column.style.setProperty("stroke-dasharray", "6 4", "important");
        column.style.setProperty("vector-effect", "non-scaling-stroke");
      }
      // Lay out panels around their content with equal title/card padding.
      const measurement = document.createElement("div");
      measurement.style.cssText = "position:fixed;visibility:hidden;pointer-events:none";
      document.body.append(measurement);
      measurement.append(svg);
      try {
        const padding = 16;
        const gap = 12;
        const columns = [...svg.querySelectorAll(".cluster > rect")];
        const cards = [...svg.querySelectorAll(".items > .node")];
        const bounds = (element) => {
          const box = element.getBBox();
          const matrix = element.transform.baseVal.consolidate()?.matrix;
          return { x: box.x + (matrix?.e ?? 0), y: box.y + (matrix?.f ?? 0), width: box.width, height: box.height };
        };
        // Mermaid's label width can consume the card's right-hand padding.
        // Expand the card when needed so it retains the same inset on both sides.
        for (const card of cards) {
          const background = card.querySelector(":scope > rect.label-container");
          const labels = [...card.querySelectorAll(":scope > .label")];
          const content = labels.map(bounds).filter((box) => box.width > 0);
          if (!background || !content.length) continue;
          const x = Number(background.getAttribute("x"));
          const width = Number(background.getAttribute("width"));
          const inset = Math.max(0, content[0].x - x);
          const right = Math.max(...content.map((box) => box.x + box.width));
          const growth = Math.max(0, right + inset - (x + width));
          if (!growth) continue;
          background.setAttribute("x", x - growth / 2);
          background.setAttribute("width", width + growth);
          for (const label of labels) {
            label.setAttribute("transform", `translate(${-growth / 2}, 0) ${label.getAttribute("transform") ?? ""}`);
          }
        }
        const groups = columns.map((column) => {
          const x = Number(column.getAttribute("x"));
          const width = Number(column.getAttribute("width"));
          return { column, x, width, cards: cards.filter((card) => {
            const box = bounds(card);
            const center = box.x + box.width / 2;
            return center >= x && center <= x + width;
          }) };
        });
        let left = groups[0]?.x ?? 0;
        for (const group of groups) {
          const { column } = group;
          const cardBackgrounds = group.cards.map((card) => card.querySelector(":scope > rect.label-container")).filter(Boolean);
          const cardWidth = Math.max(0, ...cardBackgrounds.map((background) => Number(background.getAttribute("width"))));
          for (const background of cardBackgrounds) {
            const growth = cardWidth - Number(background.getAttribute("width"));
            if (!growth) continue;
            background.setAttribute("x", Number(background.getAttribute("x")) - growth / 2);
            background.setAttribute("width", cardWidth);
            for (const label of background.parentElement.querySelectorAll(":scope > .label")) {
              label.setAttribute("transform", `translate(${-growth / 2}, 0) ${label.getAttribute("transform") ?? ""}`);
            }
          }
          const title = column.parentElement.querySelector(":scope > .cluster-label");
          const titleBox = title ? bounds(title) : { width: 0, height: 0 };
          const cardBoxes = group.cards.map(bounds);
          const width = Math.max(group.width, titleBox.width + padding * 2,
            ...cardBoxes.map((box) => box.width + padding * 2));
          const top = Number(column.getAttribute("y"));
          const shiftX = left + width / 2 - (group.x + group.width / 2);
          if (title) {
            title.setAttribute("transform", `translate(${left + (width - titleBox.width) / 2 - title.getBBox().x}, ${top + padding - title.getBBox().y})`);
          }
          const firstTop = Math.min(...cardBoxes.map((box) => box.y));
          const shiftY = top + padding + titleBox.height + padding - firstTop;
          group.cards.forEach((card) => card.setAttribute("transform", `translate(${shiftX}, ${shiftY}) ${card.getAttribute("transform") ?? ""}`));
          const bottom = cardBoxes.length
            ? Math.max(...cardBoxes.map((box) => box.y + box.height + shiftY))
            : top + padding + titleBox.height;
          column.setAttribute("x", left);
          column.setAttribute("width", width);
          column.setAttribute("height", bottom + padding - top);
          left += width + gap;
        }
        const box = svg.getBBox();
        svg.setAttribute("viewBox", `${box.x - padding} ${box.y - padding} ${box.width + padding * 2} ${box.height + padding * 2}`);
        svg.setAttribute("width", box.width + padding * 2);
        svg.setAttribute("height", box.height + padding * 2);
        svg.style.removeProperty("max-width");
      } finally {
        diagram.append(svg);
        measurement.remove();
      }
    }
    // Keep swimlane panels transparent and their titles borderless.
    for (const section of svg.querySelectorAll(".swimlane.cluster > rect")) {
      section.style.setProperty("fill", "none", "important");
      section.style.setProperty("stroke", "var(--md-primary-fg-color)", "important");
      section.style.setProperty("stroke-dasharray", "6 4", "important");
      section.style.setProperty("stroke-linecap", "butt", "important");
      section.style.setProperty("stroke-width", section.classList.contains("swimlane-title") ? "0" : "1px", "important");
    }
    // Inset lane boundaries to leave a 12px gap between adjacent sections.
    for (const lane of svg.querySelectorAll(".swimlane.cluster")) {
      const body = lane.querySelector(":scope > rect.swimlane-body");
      const title = lane.querySelector(":scope > rect.swimlane-title");
      if (!body || !title) continue;
      const horizontal = body.getAttribute("x") !== title.getAttribute("x");
      const position = horizontal ? "y" : "x";
      const dimension = horizontal ? "height" : "width";
      const size = Number(body.getAttribute(dimension));
      const inset = Math.min(6, size / 4);
      body.setAttribute(position, Number(body.getAttribute(position)) + inset);
      body.setAttribute(dimension, size - inset * 2);
    }
    if (legend) {
      for (const property of seriesProperties) {
        legend.style.setProperty(property, svg.style.getPropertyValue(property));
      }
      if (diagramFont.family) legend.style.fontFamily = diagramFont.family;
      if (diagramFont.size) legend.style.fontSize = `${diagramFont.size}px`;
    }
    result.svg = `${legend?.outerHTML ?? ""}${svg.outerHTML}`;
    const title = diagram.querySelector(
      "text.titleText, text.pieTitleText, text.diagramTitleText, text.treemapTitle, text.venn-title, text.wardley-title, text.cynefinTitle, " +
      'text[font-size="4ex"][font-weight="bold"]',
    );
    if (!title) return result;

    const heading = document.createElement("h2");
    heading.className = "deltadocs-diagram-title";
    heading.textContent = title.textContent;
    if (diagramFont.family) heading.style.fontFamily = diagramFont.family;
    title.remove();
    result.svg = `<style>
      .deltadocs-diagram-title {
        margin: 0 0 .64em;
        color: var(--md-default-fg-color);
        font-family: var(--md-text-font-family);
        font-size: 1.5em;
        font-weight: 700;
        line-height: 1.4;
        letter-spacing: -.025em;
        text-align: center;
      }
    </style>${heading.outerHTML}${legend?.outerHTML ?? ""}${svg.outerHTML}`;
    return result;
  }

  window.mermaid = {
    initialize(config) {
      options = config;
    },
    render(id, source) {
      // Mermaid initialization is shared; serialize renders so overrides cannot
      // leak into another diagram while asynchronous layout is running.
      const result = renderQueue.then(async () => {
        const revision = themeRevision;
        const result = await renderDiagram(id, source);
        const bindFunctions = result.bindFunctions;
        return { ...result, bindFunctions(root) {
          // Zensical passes its closed shadow root to this callback after mount.
          const diagram = { id, source, root };
          mountedDiagrams.set(root, diagram);
          bindFunctions?.(root);
          if (revision !== themeRevision) refreshDiagram(diagram);
        } };
      });
      renderQueue = result.catch(() => {});
      return result;
    },
  };
  async function renderDiagram(id, source) {
      configure(source);
      runtime ??= import("https://unpkg.com/mermaid@12.4.1/dist/mermaid.esm.min.mjs")
        .then(async ({ default: mermaid }) => {
          await document.fonts.ready;
          mermaid.registerIconPacks([{
            name: "deltadocs",
            icons: {
              prefix: "deltadocs",
              width: 256,
              height: 256,
              icons: {
                triangle: {
                  body: '<path fill="currentColor" fill-rule="evenodd" d="M128 32 238.851252 224H17.148748Z M128 67.555556 208.059237 206.222222H47.940763Z"/>',
                },
              },
            },
          }]);
          return mermaid;
        });
      const mermaid = await runtime;
      const fontFamily = diagramFont.family ?? getComputedStyle(document.body)
        .getPropertyValue("--md-text-font-family").trim();
      const fontSize = diagramFontSize();
      const themeVariables = paletteVariables();
      const series = seriesProperties.map((_, i) => themeVariables[`git${i}`]);
      const c4Fonts = {};
      for (const type of [
        "person", "system", "system_db", "system_queue", "container",
        "container_db", "container_queue", "component", "component_db", "component_queue",
        "boundary", "message",
      ]) {
        for (const prefix of ["", "external_"]) {
          c4Fonts[`${prefix}${type}FontSize`] = fontSize;
          c4Fonts[`${prefix}${type}FontFamily`] = fontFamily;
        }
      }
      const defaults = {
        ...options,
        theme: "base",
        fontFamily,
        ...(diagramType === "agentflow" ? {
          flowchart: {
            ...options.flowchart,
            subGraphTitleMargin: { top: 12, bottom: 12 },
            padding: 16,
          },
        } : {}),
        themeVariables: { ...options.themeVariables, ...themeVariables, fontFamily, fontSize: `${fontSize}px` },
        c4: { ...options.c4, ...c4Fonts, useMaxWidth: false },
        gantt: {
          ...options.gantt,
          fontSize,
          sectionFontSize: fontSize,
          barHeight: fontSize * 2,
          barGap: fontSize * .6,
          leftPadding: 100,
        },
        journey: {
          ...options.journey,
          actorColours: series,
          sectionFills: series,
          sectionColours: [themeVariables.primaryTextColor],
        },
        themeCSS: `${options.themeCSS ?? ""}\n${gruvboxStyles}`,
      };
      const nativeOptions = diagramConfig.options ?? {};
      const nativeVariables = { ...diagramConfig.themeVariables, ...nativeOptions.themeVariables };
      const configuration = mergeSettings(defaults, nativeOptions);
      configuration.themeVariables = { ...defaults.themeVariables, ...nativeVariables };
      mermaid.initialize(configuration);

      const result = themeTitle(await mermaid.render(id, source));
      // Mermaid scopes themeCSS under its SVG ID; a leading `svg` selector
      // there cannot match the root SVG. Apply the font in the shadow root too.
      result.svg += `<style>
        ${diagramFont.size === undefined ? "" : `
          svg text, svg tspan, svg foreignObject * {
            font-size: ${diagramFont.size}px !important;
          }
        `}
        svg {
          --md-mermaid-font-family: var(--md-text-font-family);
          --md-primary-fg-color: ${foreground("var(--deltadocs-primary-color)")};
          --md-accent-fg-color: ${foreground("var(--deltadocs-accent-color)")};
          --md-primary-fg-color--light: var(--md-primary-fg-color);
          --md-primary-fg-color--dark: var(--md-primary-fg-color);
          --md-accent-fg-color--light: var(--md-accent-fg-color);
          --md-accent-fg-color--dark: var(--md-accent-fg-color);
          --md-mermaid-node-fg-color: var(--md-primary-fg-color);
          --md-primary-fg-color--transparent: color-mix(in srgb, var(--deltadocs-primary-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-surface-base, transparent));
          --md-accent-fg-color--transparent: color-mix(in srgb, var(--deltadocs-accent-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-surface-base, transparent));
          --md-mermaid-node-bg-color: color-mix(in srgb, var(--deltadocs-primary-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color));
          --md-mermaid-sequence-actor-bg-color: var(--md-mermaid-node-bg-color);
          --md-mermaid-sequence-note-bg-color: color-mix(in srgb, var(--deltadocs-accent-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color));
          background-color: transparent !important;
        }
        svg, svg text, svg tspan, svg foreignObject * {
          font-family: var(--md-text-font-family) !important;
        }
        /* Match the site's buttons, panels, and diagram scroll wrappers. */
        svg rect {
          rx: .2rem;
          ry: .2rem;
        }
        svg .pieOuterCircle {
          display: none;
        }
        svg[aria-roledescription="gitGraph"] .arrow {
          stroke-width: 4px !important;
        }
        svg.deltadocs-c4 .c4-shape {
          --deltadocs-c4-color: var(--deltadocs-primary-color);
        }
        svg.deltadocs-c4 .c4-external {
          --deltadocs-c4-color: var(--deltadocs-accent-color);
        }
        svg.deltadocs-c4 .c4-shape :is(rect, circle, ellipse, path, polygon).label-container,
        svg.deltadocs-c4 .c4-shape .label-container :is(rect, circle, ellipse, path, polygon) {
          fill: color-mix(in srgb, var(--deltadocs-c4-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
          stroke: ${foreground("var(--deltadocs-c4-color)")} !important;
        }
        svg.deltadocs-c4 :is(.c4-boundary, .boundary) rect {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-primary-fg-color) !important;
        }
        svg.deltadocs-c4 [marker-end], svg.deltadocs-c4 [marker-start] {
          stroke: var(--md-mermaid-edge-color) !important;
        }
        svg.deltadocs-c4 marker path {
          fill: var(--md-mermaid-edge-color) !important;
          stroke: none !important;
        }
        svg.deltadocs-c4 .label, svg.deltadocs-c4 .label * {
          color: var(--md-default-fg-color) !important;
        }
        svg.deltadocs-c4 text, svg.deltadocs-c4 tspan,
        svg.deltadocs-c4 foreignObject * {
          font-size: var(--deltadocs-diagram-font-size) !important;
        }
        svg.deltadocs-c4 .deltadocs-c4-edge-label,
        svg.deltadocs-c4 .deltadocs-c4-edge-label tspan {
          paint-order: stroke;
          stroke: var(--md-default-bg-color) !important;
          stroke-width: 4px;
          stroke-linejoin: round;
        }
        svg.deltadocs-mindmap .mindmap-node {
          --deltadocs-mindmap-color: var(--deltadocs-primary-color);
        }
        svg.deltadocs-mindmap .mindmap-node > .node-bkg,
        svg.deltadocs-mindmap .mindmap-node :is(rect, circle, ellipse, path, polygon).label-container,
        svg.deltadocs-mindmap .mindmap-node .label-container :is(rect, circle, ellipse, path, polygon) {
          fill: color-mix(in srgb, var(--deltadocs-mindmap-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
          stroke: ${foreground("var(--deltadocs-mindmap-color)")} !important;
          stroke-width: 1px !important;
        }
        svg.deltadocs-mindmap .mindmap-node .label * {
          color: var(--md-default-fg-color) !important;
        }
        svg.deltadocs-mindmap .section-root > .node-bkg,
        svg.deltadocs-mindmap .section-root :is(rect, circle, ellipse, path, polygon).label-container,
        svg.deltadocs-mindmap .section-root .label-container :is(rect, circle, ellipse, path, polygon) {
          fill: var(--md-default-bg-color) !important;
          stroke: ${foreground("var(--md-default-fg-color)")} !important;
        }
        svg.deltadocs-mindmap .section-root .label *,
        svg.deltadocs-mindmap .section-root text,
        svg.deltadocs-mindmap .section-root tspan {
          color: var(--md-default-fg-color) !important;
          fill: var(--md-default-fg-color) !important;
        }
        svg.deltadocs-timeline .taskWrapper .node-bkg {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-primary-fg-color) !important;
          stroke-width: 1px;
        }
        svg.deltadocs-timeline .eventWrapper .node-bkg {
          fill: var(--md-mermaid-sequence-note-bg-color) !important;
          stroke: var(--md-accent-fg-color) !important;
          stroke-width: 1px;
        }
        svg.deltadocs-timeline .lineWrapper line {
          stroke: var(--md-mermaid-edge-color) !important;
          stroke-width: 2px;
        }
        svg.deltadocs-timeline marker path {
          fill: var(--md-mermaid-edge-color) !important;
          stroke: none !important;
        }
        svg.deltadocs-sankey .link {
          mix-blend-mode: normal !important;
        }
        svg.deltadocs-sankey .links {
          stroke-opacity: 1;
        }
        svg.deltadocs-sankey text {
          font-size: var(--deltadocs-diagram-font-size) !important;
          paint-order: stroke;
          stroke: var(--md-default-bg-color);
          stroke-width: 4px;
          stroke-linejoin: round;
        }
        svg.deltadocs-xychart text, svg.deltadocs-xychart tspan {
          font-size: var(--deltadocs-diagram-font-size) !important;
        }
        svg.deltadocs-xychart [class^="bar-plot-"] rect {
          fill: color-mix(in srgb, var(--deltadocs-plot-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
          stroke: ${foreground("var(--deltadocs-plot-color)")} !important;
          stroke-width: 1px;
        }
        svg.deltadocs-xychart [class^="line-plot-"] path {
          fill: none;
          stroke: ${foreground("var(--deltadocs-plot-color)")} !important;
          stroke-width: 2px;
        }
        svg.deltadocs-xychart :is(.axis-line, .axisl-line, .ticks) path {
          stroke: var(--md-mermaid-edge-color) !important;
          stroke-width: 1px;
        }
        svg.deltadocs-packet .packetBlock {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-primary-fg-color) !important;
          stroke-width: 1px;
        }
        svg.deltadocs-packet text, svg.deltadocs-packet tspan {
          font-size: var(--deltadocs-diagram-font-size) !important;
        }
        svg.deltadocs-packet .packetByte {
          fill: var(--md-default-fg-color--light) !important;
          font-size: 13px !important;
        }
        svg.deltadocs-quadrant .border :is(rect, line) {
          fill: none;
          stroke: ${foreground("var(--md-default-fg-color)")};
          stroke-width: 1px;
        }
        svg.deltadocs-quadrant .data-point circle {
          fill: var(--md-primary-fg-color);
          stroke: var(--md-primary-fg-color);
        }
        svg, svg foreignObject div {
          border-radius: .2rem;
        }
        svg .swimlane-label, svg .swimlane-label * {
          background: transparent !important;
        }
        .deltadocs-journey-users {
          display: flex;
          flex-wrap: wrap;
          justify-content: center;
          gap: .4rem 1.2rem;
          width: 100%;
          margin: 0 0 .75rem;
          padding: 0;
          list-style: none;
          color: var(--md-default-fg-color);
          font-family: var(--md-text-font-family);
        }
        .deltadocs-journey-users li {
          display: flex;
          align-items: center;
          gap: .4rem;
        }
        .deltadocs-journey-users span {
          width: .6rem;
          height: .6rem;
          border-radius: 50%;
          flex: none;
        }
        svg .node :is(rect, polygon, circle, ellipse), svg .cluster rect,
        svg rect.actor, svg rect.note, svg .labelBox,
        svg rect.task, svg rect.journey-section,
        svg .timeline-node .node-bkg, svg .commit-label-bkg {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-primary-fg-color) !important;
        }
        svg text, svg tspan {
          fill: var(--md-default-fg-color) !important;
        }
        svg .node .state-start, svg .node .state-end,
        svg .start-state, svg .end-state-inner {
          fill: var(--md-default-fg-color) !important;
          stroke: ${foreground("var(--md-default-fg-color)")} !important;
        }
        svg :is(.cynefinDomain, .cynefinConfusion, .cynefinItem, .cynefinItemOverflow) {
          fill: color-mix(in srgb, var(--deltadocs-cynefin-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
          fill-opacity: 1 !important;
        }
        svg :is(.cynefinConfusion, .cynefinItem, .cynefinItemOverflow) {
          stroke: ${foreground("var(--deltadocs-cynefin-color)")} !important;
          stroke-width: 1px !important;
        }
        svg :is(.cynefinBoundary, .cynefinCliff, .cynefinArrowLine) {
          stroke: var(--md-mermaid-edge-color) !important;
          stroke-width: 1px !important;
          fill: none !important;
        }
        svg .cynefinArrowHead {
          fill: var(--md-mermaid-edge-color) !important;
        }
        svg .cynefinArrowLabel {
          paint-order: stroke;
          stroke: var(--md-default-bg-color) !important;
          stroke-width: 4px;
          stroke-linejoin: round;
        }
        svg .wardley-background {
          fill: none !important;
        }
        svg .wardley-node :is(circle, rect, polygon) {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-primary-fg-color) !important;
          stroke-width: 1px !important;
        }
        svg :is(.wardley-annotation circle, .wardley-annotations-box rect) {
          fill: var(--md-mermaid-sequence-note-bg-color) !important;
          stroke: var(--md-accent-fg-color) !important;
          stroke-dasharray: 2 3;
        }
        svg :is(.wardley-annotation, .wardley-annotations-box, .wardley-notes) text {
          fill: var(--md-default-fg-color) !important;
          font-style: italic !important;
        }
        svg .ishikawa-head {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-primary-fg-color) !important;
          stroke-width: 1px !important;
        }
        svg .ishikawa-label-box {
          fill: color-mix(in srgb, var(--deltadocs-ishikawa-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
          stroke: ${foreground("var(--deltadocs-ishikawa-color)")} !important;
          stroke-width: 1px !important;
        }
        svg :is(.ishikawa-spine, .ishikawa-branch, .ishikawa-sub-branch) {
          fill: none !important;
          stroke: var(--md-mermaid-edge-color) !important;
          stroke-width: 1px !important;
        }
        svg .ishikawa-arrow {
          fill: var(--md-mermaid-edge-color) !important;
        }
        svg.deltadocs-venn text, svg.deltadocs-venn tspan {
          fill: var(--md-default-fg-color) !important;
        }
        svg.deltadocs-venn foreignObject * {
          color: var(--md-default-fg-color) !important;
        }
        svg.deltadocs-treemap :is(rect.treemapSection, rect.treemapLeaf) {
          fill: color-mix(in srgb, var(--deltadocs-treemap-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
          fill-opacity: 1 !important;
          stroke: ${foreground("var(--deltadocs-treemap-color)")} !important;
          stroke-opacity: 1 !important;
          stroke-width: 1px !important;
        }
        svg.deltadocs-treemap .treemapSectionHeader {
          fill: none !important;
          stroke: none !important;
        }
        svg.deltadocs-treemap text {
          fill: var(--md-default-fg-color) !important;
        }
        svg .em-swimlane > rect {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-mermaid-node-fg-color) !important;
        }
        svg .em-box foreignObject * {
          color: var(--md-default-fg-color) !important;
        }
        svg .em-relation {
          fill: none !important;
          stroke: var(--md-mermaid-edge-color) !important;
        }
        svg marker[id^="em-arrowhead-"] polygon {
          fill: var(--md-mermaid-edge-color) !important;
        }
        svg .radarGraticule {
          fill: none !important;
        }
        /* Hide Architecture group outlines and theme its built-in icons. */
        svg[aria-roledescription="architecture"] .node-bkg {
          fill: none !important;
          stroke: none !important;
        }
        svg[aria-roledescription="architecture"] .edge {
          stroke: var(--md-mermaid-edge-color) !important;
        }
        svg[aria-roledescription="architecture"] .arrow {
          fill: var(--md-mermaid-edge-color) !important;
        }
        svg[aria-roledescription="architecture"] svg [style*="fill:"]:not([style*="fill: none"]) {
          fill: var(--md-mermaid-node-bg-color) !important;
        }
        svg[aria-roledescription="architecture"] svg [style*="stroke:"]:not([style*="stroke: none"]) {
          stroke: var(--md-mermaid-node-fg-color) !important;
        }
        svg.deltadocs-gantt text, svg.deltadocs-gantt tspan {
          font-size: var(--deltadocs-diagram-font-size) !important;
        }
        svg.deltadocs-gantt rect.task {
          fill: color-mix(in srgb, var(--deltadocs-accent-color) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
          stroke: var(--md-accent-fg-color) !important;
        }
        svg.deltadocs-gantt rect.task[class*="active"] {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: var(--md-primary-fg-color) !important;
        }
        svg rect.note,
        svg .node:has(.noteLabel) .outer-path [fill]:not([fill="none"]) {
          fill: var(--md-mermaid-sequence-note-bg-color) !important;
        }
        svg rect.note, svg .note-edge, svg .deltadocs-comment path,
        svg .node:has(.noteLabel) .outer-path [stroke]:not([stroke="none"]) {
          stroke: var(--md-accent-fg-color) !important;
        }
        svg rect.note, svg .deltadocs-comment path,
        svg .node:has(.noteLabel) .outer-path [stroke]:not([stroke="none"]) {
          stroke-dasharray: 1 4 !important;
          stroke-linecap: round;
        }
        svg text.noteText, svg .noteText tspan, svg .noteLabel *,
        svg .deltadocs-comment .label * {
          fill: var(--md-default-fg-color) !important;
          color: var(--md-default-fg-color) !important;
          font-style: italic !important;
        }
        svg .face {
          fill: var(--md-mermaid-node-bg-color) !important;
          stroke: ${foreground("var(--md-default-fg-color)")} !important;
        }
        svg:has(.journey-section) circle:not([class]),
        svg:has(.journey-section) .mouth {
          fill: var(--md-default-fg-color) !important;
          stroke: ${foreground("var(--md-default-fg-color)")} !important;
        }
        svg .task-line {
          stroke: var(--md-mermaid-edge-color) !important;
        }
        svg .deltadocs-journey-arrow {
          stroke: var(--md-mermaid-edge-color) !important;
          stroke-width: 2px;
        }
        svg:has(.deltadocs-journey-arrow) marker path {
          fill: var(--md-mermaid-edge-color) !important;
          stroke: none !important;
        }
        svg:has(.journey-section) circle[class^="actor-"] {
          stroke: var(--md-default-bg-color) !important;
        }
        ${Array.from({ length: Math.max(24, seriesProperties.length) }, (_, i) => {
          const property = seriesProperties[i % seriesProperties.length];
          return `
          svg.deltadocs-mindmap .mindmap-node.section-${i} {
            --deltadocs-mindmap-color: var(${property});
          }
          svg.deltadocs-mindmap .section-edge-${i} {
            stroke: ${foreground(`var(${property})`)} !important;
            stroke-width: 1.5px !important;
          }
          svg circle.actor-${i} {
            fill: ${background(`var(${property})`)} !important;
            stroke: ${foreground(`var(${property})`)} !important;
          }
          svg .commit${i},
          svg .commit-highlight${i}, svg .commit-reverse${i},
          svg .branchLabelBkg.label${i},
          svg rect.task-type-${i}, svg rect.section-type-${i},
          svg .section-type-${i} .node-bkg {
            fill: color-mix(in srgb, var(${property}) var(--deltadocs-diagram-colored-bg-tint, var(--deltadocs-colored-bg-tint, 15%)), var(--deltadocs-page-color)) !important;
            stroke: ${foreground(`var(${property})`)} !important;
          }
        `; }).join("")}
      </style>`;
      // Native variables are explicit overrides of the palette and adapter CSS.
      const nativeRules = [];
      const nativeRoles = {
        primaryColor: [".node :is(rect, polygon, circle, ellipse)", "fill"],
        mainBkg: [".node :is(rect, polygon, circle, ellipse), .node .outer-path path[fill]:not([fill='none'])", "fill"],
        nodeBorder: [".node :is(rect, polygon, circle, ellipse), .node .outer-path path[stroke]:not([stroke='none'])", "stroke"],
        primaryBorderColor: [".node :is(rect, polygon, circle, ellipse)", "stroke"],
        textColor: ["text, tspan", "fill"],
        nodeTextColor: [".node text, .node tspan", "fill"],
        lineColor: [".flowchart-link, .edgePath path, .edge, .transition, .signal, .messageLine0, .messageLine1", "stroke"],
        defaultLinkColor: [".flowchart-link, .edgePath path", "stroke"],
        actorBkg: ["rect.actor", "fill"],
        actorBorder: ["rect.actor", "stroke"],
        actorTextColor: ["text.actor, text.actor tspan", "fill"],
        noteBkgColor: ["rect.note, .node:has(.noteLabel) .outer-path path[fill]:not([fill='none'])", "fill"],
        noteBorderColor: ["rect.note, .note-edge, .node:has(.noteLabel) .outer-path path[stroke]:not([stroke='none'])", "stroke"],
        noteTextColor: [".noteText, .noteText tspan, .noteLabel *", "fill"],
        clusterBkg: [".cluster rect", "fill"],
        clusterBorder: [".cluster rect", "stroke"],
        taskBkgColor: ["rect.task", "fill"],
        taskBorderColor: ["rect.task", "stroke"],
      };
      for (let index = 0; index < Math.max(24, seriesProperties.length); index++) {
        nativeRoles[`pie${index + 1}`] = [`path.pieCircle:nth-of-type(${index + 1})`, "fill"];
        nativeRoles[`git${index}`] = [`.commit${index}, .branchLabelBkg.label${index}`, "fill"];
        nativeRoles[`gitInv${index}`] = [`.commit-highlight${index}, .commit-reverse${index}`, "fill"];
        nativeRoles[`gitBranchLabel${index}`] = [`.branch-label${index}`, "fill"];
      }
      for (const [key, value] of Object.entries(nativeVariables)) {
        if (nativeRoles[key] && typeof value === "string" && CSS.supports(nativeRoles[key][1], value)) {
          const [selectors, property] = nativeRoles[key];
          nativeRules.push(`svg :is(${selectors}) { ${property}: ${value} !important; }`);
        }
      }
      if (nativeVariables.fontFamily || nativeOptions.fontFamily) {
        nativeRules.push(`svg, svg text, svg tspan, svg foreignObject * { font-family: var(--deltadocs-native-font) !important; }`);
      }
      if (nativeVariables.fontSize && CSS.supports("font-size", String(nativeVariables.fontSize))) {
        nativeRules.push(`svg text, svg tspan, svg foreignObject * { font-size: ${nativeVariables.fontSize} !important; }`);
      }
      if (nativeRules.length) {
        const template = document.createElement("template");
        template.innerHTML = result.svg;
        const svg = template.content.querySelector("svg");
        if (nativeVariables.fontFamily || nativeOptions.fontFamily) svg.style.setProperty("--deltadocs-native-font", nativeVariables.fontFamily ?? nativeOptions.fontFamily);
        // Inline adapter styles otherwise outrank even explicit native CSS.
        for (const [key, [selectors, property]] of Object.entries(nativeRoles)) {
          if (nativeVariables[key] === undefined) continue;
          for (const element of svg.querySelectorAll(selectors)) element.style.removeProperty(property);
        }
        const style = document.createElement("style");
        style.textContent = nativeRules.join("\n");
        template.content.append(style);
        result.svg = template.innerHTML;
      }
      return result;
  }
})();
