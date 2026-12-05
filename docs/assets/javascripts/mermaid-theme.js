(() => {
  const boxPaddingX = 30;
  const boxPaddingY = 15;

  const diagramTitleSelector = `
    :is(.titleText, .pieTitleText, .flowchartTitleText, .classDiagramTitleText, .statediagramTitleText),
    text:not([class]):is(svg[aria-roledescription="timeline"] > text, svg[aria-roledescription="journey"] > text)
  `;

  const diagramStyles = `
    text, tspan, foreignObject * {
      font-family: var(--md-mermaid-font-family) !important;
    }

    :is(
      .edgeTerminals .edgeLabel,
      .edgeTerminals foreignObject,
      .edgeTerminals text,
      .grid .tick text,
      .sectionTitle,
      .taskText,
      .taskTextOutsideLeft,
      .taskTextOutsideRight
    ) {
      font-size: 14px !important;
    }

    /* Mermaid gives HTML edge terminals a fixed inline height. */
    .edgeTerminals foreignObject {
      height: 1.5em !important;
    }

    .branchLabel :is(text, tspan) {
      fill: inherit !important;
    }

    :is(.noteText, .noteText tspan, .noteLabel, .noteLabel *, .note text, .note text tspan) {
      font-size: 14px !important;
      font-style: italic !important;
    }

    :is(rect.note, .statediagram-note .outer-path > path[stroke="none"]) {
      fill: color-mix(in srgb, var(--md-accent-fg-color) 20%, var(--color-dark0)) !important;
    }

    :is(rect.note, .statediagram-note .outer-path > path[stroke]:not([stroke="none"])) {
      stroke: var(--color-gray1) !important;
      stroke-width: 1px !important;
      stroke-dasharray: 4 3;
    }

    text:is(.commit-label, .tag-label) {
      letter-spacing: normal;
      word-spacing: normal;
    }

    :is(svg[aria-roledescription="pie"] .legend > text) {
      transform: translateX(6px);
    }

    /* Mermaid measures entity labels before adding the SVG's diagram role. */
    g.node:is([id^="entity-"], [id*="-entity-"]) > g[class="label"] .nodeLabel {
      display: inline-block;
      padding-inline: 20px;
    }

    g.node:is([id^="entity-"], [id*="-entity-"]) > g[class="label"] .nodeLabel * {
      letter-spacing: normal;
      word-spacing: normal;
    }

    :is(svg[aria-roledescription="journey"] text:is(.journey-section, .task)) {
      fill: var(--md-default-fg-color--light) !important;
    }

    :is(svg[aria-roledescription="journey"] :is(text.journey-section, text.journey-section tspan, foreignObject .journey-section .label)) {
      font-size: 15px !important;
    }

    :is(svg[aria-roledescription="journey"] :is(text.task, text.task tspan, foreignObject .task .label)) {
      font-size: 14px !important;
    }

    :is(
      rect.actor,
      svg[aria-roledescription="stateDiagram"] :is(.node, .statediagram-cluster) rect,
      svg[aria-roledescription="gantt"] rect.task,
      svg[aria-roledescription="journey"] rect:is(.journey-section, .task)
    ) {
      rx: 0;
      ry: 0;
    }

    /* Match the Flowchart's borders and connectors. */
    :is(
      .actor-line,
      .loopLine,
      .messageLine0,
      .messageLine1,
      path:is(.outer-path, .divider),
      :is(.outer-path, .divider, svg[aria-roledescription="stateDiagram"] .node)
        path[stroke]:not([stroke="none"], [stroke-width="0"]),
      line[class^="node-line-"],
      line[marker-end],
      .pieOuterCircle,
      .pieCircle,
      rect.task,
      circle.face
    ) {
      stroke-width: 1px !important;
    }

    :is(svg[aria-roledescription="gitGraph"] path.arrow) {
      stroke-width: 4px !important;
    }

    :is(svg[aria-roledescription="gantt"] rect.section) {
      fill: none !important;
    }

    :is(svg[aria-roledescription="pie"] .pieOuterCircle) {
      stroke: none;
    }

    :is(svg[aria-roledescription="timeline"] path.node-bkg) {
      stroke: var(--md-mermaid-node-fg-color);
      stroke-width: 1px;
    }

    :is(svg[aria-roledescription="timeline"] line[class^="node-line-"]) {
      visibility: hidden;
    }

    :is(svg[aria-roledescription="journey"] rect:is(.journey-section, .task)) {
      stroke: var(--color-gray1) !important;
    }

    :is(svg[aria-roledescription="journey"] circle.face + g) :is(circle, path) {
      stroke: var(--color-dark0) !important;
      fill: var(--color-dark0) !important;
    }

    .actor-line,
    circle.face,
    line[marker-end],
    line[class^="node-line-"],
    marker:not([id$="-sequencenumber"]) > :is(path, polygon, polyline, circle, line) {
      stroke: var(--md-mermaid-edge-color) !important;
    }

    :is(svg[aria-roledescription="timeline"] line[marker-end][stroke-dasharray]) {
      stroke-dasharray: 3 3;
    }

    marker:is(.composition, .dependency, [id$="-arrowhead"], [id$="-crosshead"]) > :is(path, polygon) {
      fill: var(--md-mermaid-edge-color) !important;
    }

    marker.er > circle {
      fill: var(--md-mermaid-label-bg-color) !important;
    }
  `;

  function styleRenderedDiagram(root) {
    const svg = root.querySelector("svg");
    const title = svg?.querySelector(diagramTitleSelector);
    const type = svg?.getAttribute("aria-roledescription");
    if (!title && !["sequence", "timeline", "journey", "gitGraph", "requirement"].includes(type)) return;

    if (!svg.getBoundingClientRect().width) {
      const observer = new ResizeObserver(() => {
        if (!svg.getBoundingClientRect().width) return;
        observer.disconnect();
        styleRenderedDiagram(root);
      });
      observer.observe(svg);
      return;
    }

    if (type === "sequence") {
      fitSequenceNotes(svg);
      padSequenceLoops(svg);
    }
    if (type === "timeline") fitTimelineCards(svg);
    if (type === "requirement") padRequirementBoxes(svg);
    if (type === "journey") {
      fitJourneyBoxes(svg);
      positionJourneyLegend(svg, title);
    }
    if (type === "gitGraph") {
      spaceGitBranches(svg);
      fitGitCommitLabels(svg);
    }
    if (title) positionDiagramTitle(svg, title);
  }

  function fitSequenceNotes(svg) {
    for (const note of svg.querySelectorAll('g[data-et="note"]')) {
      const box = note.querySelector("rect.note");
      if (!box) continue;

      const next = box.nextSibling;
      box.remove();
      const label = note.getBBox();
      note.insertBefore(box, next);

      // Mermaid uses one margin for both axes. Fit the box to the rendered label.
      const top = label.y - boxPaddingY;
      const height = label.height + 2 * boxPaddingY;
      const originalTop = box.y.baseVal.value;
      if (label.height && top >= originalTop && top + height <= originalTop + box.height.baseVal.value) {
        box.setAttribute("y", top);
        box.setAttribute("height", height);

        const left = label.x - boxPaddingX;
        const width = label.width + 2 * boxPaddingX;
        const viewBox = svg.viewBox.baseVal;
        if (left >= viewBox.x && left + width <= viewBox.x + viewBox.width) {
          box.setAttribute("x", left);
          box.setAttribute("width", width);
        }
      }
    }
  }

  function padRequirementBoxes(svg) {
    for (const node of svg.querySelectorAll("g.node")) {
      const box = node.querySelector(".outer-path");
      const labels = [...node.querySelectorAll(":scope > g.label")];
      if (!box || !labels.length) continue;

      const bounds = box.getBBox();
      const scale = svg.getScreenCTM().a;
      const rows = labels.map(label => {
        const foreignObject = label.querySelector("foreignObject");
        const content = foreignObject?.querySelector("div");
        if (content) {
          content.style.fontSize = "14px";
          for (const child of content.querySelectorAll("*")) child.style.fontSize = "14px";
          const text = content.getBoundingClientRect();
          foreignObject.setAttribute("width", Math.max(text.width / scale, content.scrollWidth));
          foreignObject.setAttribute("height", Math.max(text.height / scale, content.scrollHeight));
        }
        return { label, bounds: label.getBBox() };
      });
      const totalTextHeight = rows.reduce((total, row) => total + row.bounds.height, 0);
      const outerPadding = 10;
      const dividerPadding = 8;
      const gap = Math.max(0, (bounds.height - 2 * outerPadding - totalTextHeight - 2 * dividerPadding) / Math.max(1, rows.length - 2));
      const bodyWidth = Math.max(0, ...rows.slice(2).map(row => row.bounds.width));
      const bodyX = bounds.x + Math.max(4, Math.min(boxPaddingX, (bounds.width - bodyWidth) / 2));
      let y = bounds.y + outerPadding;
      let dividerY;
      for (const [index, row] of rows.entries()) {
        const x = index < 2
          ? bounds.x + (bounds.width - row.bounds.width) / 2
          : bodyX;
        if (index >= 2) {
          for (const text of row.label.querySelectorAll("foreignObject div, foreignObject p")) {
            text.style.textAlign = "left";
          }
        }
        row.label.setAttribute("transform", `translate(${x - row.bounds.x} ${y - row.bounds.y})`);
        y += row.bounds.height;
        if (index === 1 && rows.length > 2) {
          dividerY = y + dividerPadding;
          y += 2 * dividerPadding;
        } else {
          y += gap;
        }
      }
      const divider = node.querySelector(":scope > .divider");
      if (divider && rows.length > 2) {
        const line = divider.getBBox();
        divider.setAttribute("transform", `translate(0 ${dividerY - line.y})`);
      }
    }
  }

  function padSequenceLoops(svg) {
    for (const frame of svg.querySelectorAll('g[data-et="control-structure"]')) {
      if (frame.querySelector(".labelText")?.textContent.trim() !== "loop") continue;
      const lines = [...frame.querySelectorAll("line.loopLine")];
      if (!lines.length) continue;

      const left = Math.min(...lines.flatMap(line => [line.x1.baseVal.value, line.x2.baseVal.value]));
      const right = Math.max(...lines.flatMap(line => [line.x1.baseVal.value, line.x2.baseVal.value]));
      // Add 20px to Mermaid's default 10px frame inset without moving messages.
      for (const line of lines) {
        for (const name of ["x1", "x2"]) {
          const value = line[name].baseVal.value;
          if (value === left) line.setAttribute(name, value - 20);
          if (value === right) line.setAttribute(name, value + 20);
        }
      }
      const tab = frame.querySelector(".labelBox");
      if (tab) {
        const bounds = tab.getBBox();
        const offset = right + 20 - bounds.x - bounds.width;
        for (const label of frame.querySelectorAll(".labelBox, .labelText")) {
          label.setAttribute("transform", `translate(${offset} 0)`);
        }
      }

      const top = Math.min(...lines.flatMap(line => [line.y1.baseVal.value, line.y2.baseVal.value]));
      for (const heading of frame.querySelectorAll(".loopText")) {
        const parts = [...heading.querySelectorAll("tspan")];
        const first = parts[0] ?? heading;
        const last = parts.at(-1) ?? heading;
        first.textContent = first.textContent.replace(/^\s*\[\s*/, "");
        last.textContent = last.textContent.replace(/\s*\]\s*$/, "");
        heading.setAttribute("class", "labelText loopHeading");
        for (const span of heading.querySelectorAll("tspan")) span.setAttribute("class", "labelText");
        const bounds = heading.getBBox();
        const x = left - 20;
        const width = bounds.width + 12;
        const height = Math.max(tab?.getBBox().height ?? 20, bounds.height + 4);
        const background = document.createElementNS(svg.namespaceURI, "polygon");
        background.setAttribute("class", "labelBox loopHeadingBox");
        background.setAttribute(
          "points",
          `${x},${top} ${x + width},${top} ${x + width},${top + height} ${x},${top + height}`
        );
        frame.insertBefore(background, heading);
        heading.setAttribute("transform", `translate(${x + 6 - bounds.x} ${top + (height - bounds.height) / 2 - bounds.y})`);
        if (tab) {
          const label = frame.querySelector(".labelText:not(.loopHeading)");
          const tabWidth = Math.max(50, (label?.getBBox().width ?? 0) + 12);
          const tabX = right + 20 - tabWidth;
          tab.removeAttribute("transform");
          tab.setAttribute(
            "points",
            `${tabX},${top} ${tabX + tabWidth},${top} ${tabX + tabWidth},${top + height} ${tabX},${top + height}`
          );
          if (label) {
            const text = label.getBBox();
            label.setAttribute(
              "transform",
              `translate(${tabX + (tabWidth - text.width) / 2 - text.x} ${top + (height - text.height) / 2 - text.y})`
            );
          }
        }
      }
    }
  }

  function fitTimelineCards(svg) {
    for (const card of svg.querySelectorAll(".timeline-node")) {
      const box = card.querySelector("path.node-bkg");
      const line = card.querySelector('line[class^="node-line-"]');
      const text = card.querySelector("text");
      if (!box || !line || !text) continue;

      const label = text.getBBox();
      const center = (line.x1.baseVal.value + line.x2.baseVal.value) / 2;
      const bottom = line.y1.baseVal.value;
      // Keep the bottom edge attached to its connector and leave a gap between adjacent cards.
      const width = Math.min(label.width + 2 * boxPaddingX, line.x2.baseVal.value - line.x1.baseVal.value + 6);
      const height = label.height + 2 * boxPaddingY;
      const left = center - width / 2;
      const top = bottom - height;
      box.setAttribute("d", `M${left} ${top} h${width} v${height} h${-width} Z`);
      line.setAttribute("x1", left);
      line.setAttribute("x2", left + width);
      text.parentElement.setAttribute(
        "transform",
        `translate(${center - label.x - label.width / 2}, ${top + boxPaddingY - label.y})`
      );
    }
  }

  function fitJourneyBoxes(svg) {
    const boxes = [...svg.querySelectorAll("rect:is(.journey-section, .task)")];
    const cardGap = 12;
    const taskGroups = [];
    let sectionBottom = null;
    let rowHeight = 0;

    for (const box of boxes) {
      const group = box.parentElement;
      const labels = group.querySelectorAll("text:is(.task, .journey-section)");
      if (!labels.length || group.querySelector("foreignObject")) continue;

      const textBounds = [...labels].map(label => label.getBBox());
      const textTop = Math.min(...textBounds.map(bounds => bounds.y));
      const textBottom = Math.max(...textBounds.map(bounds => bounds.y + bounds.height));
      const height = textBottom - textTop + 2 * boxPaddingY;
      if (box.classList.contains("task")) {
        rowHeight = Math.max(rowHeight, height);
        taskGroups.push({ box, group, labels, textTop, height });
      } else {
        const top = box.y.baseVal.value;
        const offsetY = top + boxPaddingY - textTop;
        for (const label of labels) label.y.baseVal.getItem(0).value += offsetY;
        box.setAttribute("height", height);
        sectionBottom = Math.max(sectionBottom ?? top, top + height);
      }
    }

    const arrow = svg.querySelector("line[marker-end]");
    if (!arrow || !boxes.length) return;

    const rowTop = sectionBottom === null
      ? taskGroups[0]?.box.y.baseVal.value ?? 0
      : sectionBottom + cardGap;
    const rowBottom = rowTop + rowHeight;
    const scoreOffset = taskGroups.length ? Math.max(0, rowBottom + cardGap - arrow.y1.baseVal.value) : 0;
    for (const { box, group, labels, textTop, height } of taskGroups) {
      const offsetY = rowTop + boxPaddingY + (rowHeight - height) / 2 - textTop;
      for (const label of labels) label.y.baseVal.getItem(0).value += offsetY;
      box.setAttribute("y", rowTop);
      box.setAttribute("height", rowHeight);
      for (const actor of group.querySelectorAll('circle[class^="actor-"]')) actor.setAttribute("cy", rowTop);

      const connector = group.querySelector("line.task-line");
      if (connector) {
        connector.setAttribute("y1", rowBottom);
        connector.setAttribute("y2", connector.y2.baseVal.value + scoreOffset);
      }
      if (scoreOffset) {
        const face = group.querySelector("circle.face");
        face?.setAttribute("transform", `translate(0 ${scoreOffset})`);
        const features = face?.nextElementSibling;
        if (features?.matches("g")) features.setAttribute("transform", `translate(0 ${scoreOffset})`);
      }
    }

    const lastBoxEdge = Math.max(...boxes.map(box => box.x.baseVal.value + box.width.baseVal.value));
    const { x, y, width, height } = svg.viewBox.baseVal;
    const end = lastBoxEdge + cardGap;
    const frameWidth = Math.max(width, end + cardGap - x);
    const frameHeight = height + scoreOffset;
    arrow.setAttribute("x2", end);
    arrow.setAttribute("y1", arrow.y1.baseVal.value + scoreOffset);
    arrow.setAttribute("y2", arrow.y2.baseVal.value + scoreOffset);
    if (frameWidth !== width || scoreOffset) {
      svg.setAttribute("viewBox", `${x} ${y} ${frameWidth} ${frameHeight}`);
      if (svg.getAttribute("width") !== "100%") {
        svg.setAttribute("width", frameWidth);
        svg.setAttribute("height", frameHeight);
      }
    }
  }

  function positionDiagramTitle(svg, title) {
    const { x, y, width, height } = svg.viewBox.baseVal;
    if (!width || !height) return;

    const titleGap = 16;
    const titlePadding = 8;

    title.remove();
    const diagram = svg.getBBox();
    // Mermaid's pie viewBox can have uneven padding around the plotted content.
    const center = title.classList.contains("pieTitleText")
      ? diagram.x + diagram.width / 2
      : x + width / 2;
    svg.append(title);
    title.setAttribute("x", center);
    title.setAttribute("y", 0);
    title.style.textAnchor = "middle";

    const bounds = title.getBBox();
    title.setAttribute("y", diagram.y - titleGap - bounds.y - bounds.height);

    const top = diagram.y - titleGap - bounds.height - titlePadding;
    const frameHeight = y + height - top;
    const frameWidth = Math.max(width, bounds.width + 2 * titlePadding);
    const left = center - frameWidth / 2;
    svg.setAttribute("viewBox", `${left} ${top} ${frameWidth} ${frameHeight}`);
    if (svg.getAttribute("width") === "100%") {
      svg.style.height = "auto";
    } else {
      svg.setAttribute("height", frameHeight);
      if (frameWidth > width) svg.setAttribute("width", frameWidth);
    }
  }

  function positionJourneyLegend(svg, title) {
    const swatches = svg.querySelectorAll(':scope > circle[class^="actor-"]');
    const labels = svg.querySelectorAll(":scope > text.legend");
    if (!swatches.length || !labels.length) return;

    const legend = document.createElementNS(svg.namespaceURI, "g");
    legend.classList.add("journey-legend");
    for (const node of svg.querySelectorAll(':scope > circle[class^="actor-"], :scope > text.legend')) {
      if (node.localName === "circle") {
        legend.append(document.createElementNS(svg.namespaceURI, "g"));
      }
      legend.lastElementChild?.append(node);
    }

    title?.remove();
    const diagram = svg.getBBox();
    svg.append(legend);

    const itemGap = 24;
    let nextX = 0;
    for (const item of legend.children) {
      const swatch = item.querySelector("circle").getBBox();
      const labelX = swatch.x + swatch.width + 10;
      for (const label of item.querySelectorAll("text.legend")) {
        label.setAttribute("transform", `translate(${labelX - label.getBBox().x} 0)`);
      }
      const itemBounds = item.getBBox();
      item.setAttribute("transform", `translate(${nextX - itemBounds.x} ${-itemBounds.y})`);
      nextX += itemBounds.width + itemGap;
    }

    const bounds = legend.getBBox();
    const center = diagram.x + diagram.width / 2;
    const legendTop = diagram.y + diagram.height + 16;
    legend.setAttribute("transform", `translate(${center - bounds.x - bounds.width / 2} ${legendTop - bounds.y})`);
    if (title) svg.append(title);

    const padding = 12;
    const { y } = svg.viewBox.baseVal;
    const width = Math.max(diagram.width, bounds.width) + 2 * padding;
    const height = legendTop + bounds.height + padding - y;
    svg.setAttribute("viewBox", `${center - width / 2} ${y} ${width} ${height}`);
    if (svg.getAttribute("width") === "100%") {
      svg.style.maxWidth = `${width}px`;
    } else {
      svg.setAttribute("width", width);
      svg.setAttribute("height", height);
    }
  }

  function spaceGitBranches(svg) {
    const branches = [...svg.querySelectorAll("line.branch")];
    if (branches.length < 2 || branches.some(line => line.y1.baseVal.value !== line.y2.baseVal.value)) return;

    const rows = branches.map(line => line.y1.baseVal.value).sort((a, b) => a - b);
    const first = rows[0];
    const pitch = rows[1] - first;
    if (!pitch) return;

    const scale = 1 + 24 / pitch;
    const nearestRow = y => rows.reduce((best, row) => Math.abs(row - y) < Math.abs(best - y) ? row : best, first);
    const offset = y => (y - first) * (scale - 1);
    const move = (element, row) => {
      if (!element || row === first) return;
      const current = element.getAttribute("transform");
      element.setAttribute("transform", `translate(0 ${offset(row)})${current ? ` ${current}` : ""}`);
    };

    for (const line of branches) {
      const row = line.y1.baseVal.value;
      move(line, row);
      const background = line.nextElementSibling;
      if (background?.matches(".branchLabelBkg")) {
        move(background, row);
        move(background.nextElementSibling, row);
      }
    }

    const arrows = svg.querySelector(".commit-arrows");
    if (arrows) {
      // Stretch the connecting paths around the first branch while keeping their stroke width.
      arrows.setAttribute("transform", `matrix(1 0 0 ${scale} 0 ${offset(0)})`);
      for (const path of arrows.querySelectorAll("path.arrow")) path.setAttribute("vector-effect", "non-scaling-stroke");
    }

    for (const bullet of svg.querySelectorAll(".commit-bullets > .commit")) {
      const bounds = bullet.getBBox();
      move(bullet, nearestRow(bounds.y + bounds.height / 2));
    }

    // Mermaid positions horizontal commit labels 25px below their branch.
    for (const label of svg.querySelectorAll(".commit-label")) {
      move(label.parentElement, nearestRow(label.y.baseVal.getItem(0).value - 25));
    }

    let previousTag;
    for (const background of svg.querySelectorAll(".tag-label-bkg")) {
      const hole = background.nextElementSibling;
      const label = hole?.nextElementSibling;
      if (!hole?.matches(".tag-hole") || !label?.matches(".tag-label")) continue;
      const bounds = label.getBBox();
      const center = bounds.x + bounds.width / 2;
      const y = label.y.baseVal.getItem(0).value;
      const row = previousTag && Math.abs(center - previousTag.center) < 1 && y === previousTag.y - 20
        ? previousTag.row
        : nearestRow(y + 16);
      for (const part of [background, hole, label]) move(part, row);
      previousTag = { center, y, row };
    }

    const { x, y, width, height } = svg.viewBox.baseVal;
    const frameHeight = height + offset(rows.at(-1));
    svg.setAttribute("viewBox", `${x} ${y} ${width} ${frameHeight}`);
    if (svg.getAttribute("width") === "100%") svg.style.height = "auto";
    else svg.setAttribute("height", frameHeight);
  }

  function fitGitCommitLabels(svg) {
    const labels = svg.querySelectorAll("text.commit-label");
    if (!labels.length) return;

    for (const label of labels) {
      const box = label.previousElementSibling;
      if (!box?.matches("rect.commit-label-bkg")) continue;

      const text = label.getBBox();
      const centerX = box.x.baseVal.value + box.width.baseVal.value / 2;
      const centerY = box.y.baseVal.value + box.height.baseVal.value / 2;
      const width = text.width + 12;
      const height = text.height + 6;

      label.x.baseVal.getItem(0).value += centerX - text.x - text.width / 2;
      label.y.baseVal.getItem(0).value += centerY - text.y - text.height / 2;
      box.setAttribute("x", centerX - width / 2);
      box.setAttribute("y", centerY - height / 2);
      box.setAttribute("width", width);
      box.setAttribute("height", height);
    }

    const view = svg.viewBox.baseVal;
    const bounds = svg.getBBox();
    const padding = 8;
    const x = Math.min(view.x, bounds.x - padding);
    const y = Math.min(view.y, bounds.y - padding);
    const width = Math.max(view.x + view.width, bounds.x + bounds.width + padding) - x;
    const height = Math.max(view.y + view.height, bounds.y + bounds.height + padding) - y;
    svg.setAttribute("viewBox", `${x} ${y} ${width} ${height}`);
    if (svg.getAttribute("width") === "100%") {
      svg.style.maxWidth = `${width}px`;
      svg.style.height = "auto";
    } else {
      svg.setAttribute("width", width);
      svg.setAttribute("height", height);
    }
  }

  function styleDiagramArrows(result) {
    if (!/aria-roledescription="(?:timeline|journey)"/.test(result.svg)) return result;

    const markup = document.createElement("template");
    markup.innerHTML = result.svg;

    const marker = markup.content.querySelector('marker[id$="-arrowhead"]');
    const path = marker?.querySelector("path");
    if (path) {
      // Match Mermaid's Sequence arrowhead and keep the timeline's marker ID.
      marker.setAttribute("refX", "7.9");
      marker.setAttribute("refY", "5");
      marker.setAttribute("markerUnits", "userSpaceOnUse");
      marker.setAttribute("markerWidth", "12");
      marker.setAttribute("markerHeight", "12");
      marker.setAttribute("orient", "auto-start-reverse");
      path.setAttribute("d", "M -1 0 L 10 5 L 0 10 z");
    }
    return { ...result, svg: markup.innerHTML };
  }

  function gruvboxTheme(palette, fontFamily) {
    const color = name => palette.getPropertyValue(name).trim();
    const background = color("--md-default-bg-color");
    const text = color("--md-default-fg-color--light");
    const accent = color("--md-accent-fg-color");
    const border = color("--md-mermaid-node-fg-color");
    const surface = color("--md-mermaid-node-bg-color");
    const raised = color("--color-dark3");
    const darkText = color("--color-dark0");
    const series = ["green2", "aqua2", "yellow2", "blue2", "orange2", "purple2", "red2", "light2"]
      .map(name => color(`--color-${name}`));
    const surfaces = ["dark1", "dark3", "dark4"].map(name => color(`--color-${name}`));
    const themeVariables = {
      darkMode: true,
      fontFamily,
      background,
      textColor: text,
      primaryColor: surface,
      secondaryColor: raised,
      tertiaryColor: color("--color-dark2"),
      primaryTextColor: text,
      secondaryTextColor: text,
      tertiaryTextColor: text,
      primaryBorderColor: border,
      secondaryBorderColor: border,
      tertiaryBorderColor: border,
      lineColor: text,
      arrowheadColor: text,
      noteBkgColor: accent,
      noteTextColor: text,
      noteBorderColor: border,
      edgeLabelBackground: background,
      scaleLabelColor: text,
      gridColor: text,
      taskBorderColor: border,
      taskBkgColor: raised,
      activeTaskBorderColor: accent,
      activeTaskBkgColor: accent,
      altSectionBkgColor: background,
      pieSectionTextColor: darkText,
      pieStrokeColor: background,
      pieOuterStrokeColor: text,
      pieOpacity: 1,
      faceColor: text,
      commitLabelFontSize: "14px",
      tagLabelFontSize: "14px",
      relationLabelBackground: background,
    };

    for (let index = 0; index < 12; index += 1) {
      const seriesColor = series[index % series.length];
      themeVariables[`pie${index + 1}`] = seriesColor;
      themeVariables[`cScale${index}`] = surfaces[index % surfaces.length];
      themeVariables[`cScaleInv${index}`] = text;
      themeVariables[`git${index}`] = seriesColor;
      themeVariables[`gitBranchLabel${index}`] = darkText;
      themeVariables[`gitInv${index}`] = background;
      themeVariables[`fillType${index}`] = surfaces[index % surfaces.length];
      themeVariables[`actor${index}`] = seriesColor;
    }

    return {
      theme: "base",
      themeVariables,
      journey: {
        taskFontFamily: fontFamily,
        titleFontFamily: fontFamily,
        titleColor: text,
        sectionFills: surfaces,
        sectionColours: [text],
        actorColours: series,
      },
    };
  }

  let configuration;
  let titleFont;
  let renderer;

  // Material supplies the default diagram styles before it renders the first block.
  window.mermaid = {
    initialize(options) {
      const palette = getComputedStyle(document.body);
      const fontFamily = palette.getPropertyValue("--md-mermaid-font-family").trim();
      const heading = document.querySelector("article.md-typeset h2");
      const {
        fontSize = "25px",
        fontWeight = "300",
        fontStyle = "normal",
        letterSpacing = "-0.01em",
        lineHeight = "1.4",
        color = "var(--md-typeset-color)",
      } = heading ? getComputedStyle(heading) : {};
      titleFont = `${fontStyle} ${fontWeight} ${fontSize} ${fontFamily}`;
      const titleStyles = `
        ${diagramTitleSelector} {
          font-size: ${fontSize} !important;
          font-weight: ${fontWeight} !important;
          font-style: ${fontStyle} !important;
          letter-spacing: ${letterSpacing} !important;
          line-height: ${lineHeight} !important;
          fill: ${color} !important;
        }
      `;
      const defaults = document.body.dataset.mdColorScheme === "gruvbox" ? gruvboxTheme(palette, fontFamily) : {};
      configuration = {
        ...defaults,
        ...options,
        themeVariables: { ...defaults.themeVariables, ...options.themeVariables },
        journey: { ...defaults.journey, ...options.journey },
        fontFamily,
        themeCSS: `${options.themeCSS ?? ""}\n${diagramStyles}\n${titleStyles}`,
      };
    },

    render(id, source) {
      renderer ??= import("https://unpkg.com/mermaid@11/dist/mermaid.esm.min.mjs").then(async ({ default: mermaid }) => {
        // Load the font before Mermaid measures labels.
        await Promise.all([
          document.fonts.load(`16px ${configuration.fontFamily}`).catch(() => []),
          document.fonts.load(titleFont).catch(() => []),
        ]);
        mermaid.initialize(configuration);
        return mermaid;
      });

      return renderer
        .then(mermaid => mermaid.render(id, source))
        .then(result => ({ ...styleDiagramArrows(result), fn: styleRenderedDiagram }));
    },
  };
})();
