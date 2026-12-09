---
icon: lucide/history
---

# Changelog

## Unreleased

### Added

- One versioned, self-contained DeltaDocs Agent Skill with workflow references
  and reusable documentation templates, included in Python distributions.
- Offline project-local skill install, update, status, removal and export commands;
  verified agent discovery paths, relative aliases and a copy fallback.
- Managed-file hashes, conflict reporting, modification protection, dry runs,
  JSON results and staged update rollback.
- An optional setup wizard integration and deterministic non-interactive setup
  that preserves existing configuration and pages.
- Supported skills CLI discovery configuration, AI integration documentation,
  lifecycle/security tests and evaluation scenarios.
- `deltadocs --version` for package-version discovery.

### Changed

- Setup groups related color schemes in keyboard-selectable columns by family,
  wrapping long families to fit the terminal width.

- The setup wizard has seven steps, including optional AI integration.
- Default LLM output now includes `llms-full.txt` through the pinned engine's
  existing `full_output` option, alongside `llms.txt` when output is enabled.
