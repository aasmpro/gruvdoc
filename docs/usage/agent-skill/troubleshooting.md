---
icon: lucide/wrench
---

# Troubleshooting

| Problem | Next step |
| --- | --- |
| Agent does not discover the skill | Check the current project root, selected agent path, client permissions and reload requirements. |
| Installation reports modified | Inspect listed paths and merge/back up edits before an explicit force update. |
| Missing managed resource | Status reports modified; inspect why it disappeared, then restore it or force update. |
| Unmanaged/conflicting installation | Keep it under its original installer or move it explicitly after reviewing it. Force does not adopt it. |
| Broken link | Inspect the shared path and run install/update for the affected agent. Unexpected links are refused. |
| Symlink creation unavailable | Use --copy; installation also falls back to copying when creating a link fails. |
| Symlink parent rejected | Use a project with ordinary agent directories; the installer does not traverse symlink parents. |
| Permission failure | Check project-directory permissions. Administrator access should not be needed. |
| Optional integration failed during setup | Documentation setup can still succeed; run skill install separately to diagnose. |
| Agent proposes unsupported settings | Check installed package version, bundled defaults/options and pinned engine behavior. |

Skill operations need neither network access nor Node.js. Fresh site builds can
still require fonts/content-icon downloads and reader-side Mermaid has a runtime
origin dependency. See [runtime compatibility](../compatibility.md).

A successful install proves resources were placed at documented paths. It does
not prove client discovery in every version or model task performance.
