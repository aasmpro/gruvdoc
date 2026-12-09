// Zensical 0.1.5 renders the search dialog inside an open shadow root.
(() => {
  const styled = new WeakSet();

  function styleSearch() {
    for (const host of document.body.children) {
      const root = host.shadowRoot;
      if (!root || styled.has(root)) continue;
      const nativeStyle = root.querySelector("style");
      if (!nativeStyle?.textContent.includes("--color-backdrop")) continue;

      // Search mounts its controls after the shadow root; keep their DOM order
      // aligned with their visual order as the component updates.
      let searchButton;
      function orderControls() {
        const controls = root.querySelector(".k");
        if (!controls) return;
        if (!searchButton || !controls.contains(searchButton)) {
          searchButton = controls.querySelector("button:not([aria-controls])");
        }
        const filterButton = controls.querySelector("button[aria-controls]");
        if (!searchButton || !filterButton) return;
        if (controls.firstElementChild !== filterButton) controls.prepend(filterButton);
        if (controls.lastElementChild !== searchButton) controls.append(searchButton);
      }
      new MutationObserver(orderControls).observe(root, { childList: true, subtree: true });
      orderControls();

      const style = document.createElement("style");
      // The pinned component uses `.s` for the backdrop, `.n` for the box,
      // and `.o` for the filter panel.
      style.textContent = `
        .s {
          background-color: var(--deltadocs-header-bg-color, var(--md-default-bg-color--light));
          -webkit-backdrop-filter: blur(.4rem);
          backdrop-filter: blur(.4rem);
        }
        .n {
          /* Search uses RGB channel tokens for text, icons and hover states. */
          --color-foreground: 249 245 215;
          --color-background: 0 0 0;
          --color-background-subtle: 40 40 40;
          color-scheme: dark;
          background-color: var(--md-default-bg-color);
          color: var(--md-default-fg-color);
        }
        .n, .o, button, textarea, select,
        input:not([type="checkbox"]):not([type="radio"]):not([type="hidden"]) {
          border-radius: var(--deltadocs-border-radius, .2rem) !important;
        }
        /* Only the filter panel has a colored fill; the main box uses page color. */
        .o {
          border-width: var(--deltadocs-border-size, 0) !important;
          border-style: solid !important;
          border-color: var(--deltadocs-border-color, currentColor) !important;
        }
        /* Match the page header's icon size and theme foreground. */
        .e {
          color: var(--md-default-fg-color);
        }
        .e svg {
          width: 1rem;
          height: 1rem;
          stroke: currentColor;
          opacity: 1;
        }
        .e:is(:hover, :focus-visible) {
          color: var(--md-primary-fg-color);
        }
        .o {
          order: -1;
          border-inline-start: 0;
          border-inline-end: 1px solid rgb(var(--color-foreground) / var(--alpha-lightest));
          background-color: var(--md-primary-fg-color--transparent);
        }
        @media (max-width: 680px) {
          .o {
            inset-inline-start: 0;
            inset-inline-end: auto;
          }
        }
        .i::before,
        .e::before {
          background-color: var(--md-accent-fg-color--transparent);
        }
        .i mark {
          color: var(--md-accent-fg-color);
          background-color: var(--md-accent-fg-color--transparent);
          font-weight: 700;
          text-decoration: underline;
          text-decoration-style: solid;
          text-underline-offset: .15em;
        }
        .t.h,
        .t:hover {
          color: var(--md-accent-fg-color);
        }
      `;
      root.appendChild(style);
      styled.add(root);
    }
  }

  new MutationObserver(styleSearch).observe(document.body, { childList: true });
  styleSearch();
})();
