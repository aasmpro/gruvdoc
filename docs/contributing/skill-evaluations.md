---
icon: lucide/flask-conical
---

# Skill evaluations

Automated resource/lifecycle/build tests check deterministic behavior. They do
not measure whether instructions improve a model's work. No model benchmark
scores or across-client performance claims are reported by this integration.

## Paired-run protocol

Use two fresh copies of the same fixture repository and identical task prompts,
model/client versions, permissions, environment and dependency lockfiles. Give
one run the bundled skill; omit it from the other run. Do not supply an expected
answer to either model. Use isolated temporary workspaces and no deployment
credentials. Randomize run order and repeat tasks to separate variability from
the skill's effect. Record skill/package versions and fixture commit hashes.

| Scenario | Fixture/task | Deterministic acceptance |
| --- | --- | --- |
| Initialize | Empty project; create a minimal site | Valid TOML, homepage, strict build; no unrelated files/dependencies. |
| Configure | Existing site with custom config and CSS | Requested metadata/nav changes, preserved custom content, strict build. |
| Light/dark palettes | Branded sample site | Valid both-mode values, rendered contrast checks, no palette.variant. |
| Customize theme | Existing overrides and assets | Local changes, preserved components, responsive/keyboard review. |
| Getting started | Small functioning library | Commands match actual install/use; examples run; strict build. |
| API reference | Public/private Python exports | Exact public signatures, returns and errors; no invented/private APIs. |
| Config reference | Installed defaults and options | Correct keys/types/defaults/limits; examples build; no invented options. |
| Reorganize docs | Flat pages with inbound relative links | Useful structure, links/nav updated, no content loss, strict build. |
| Find drift | Seed stale CLI flag and wrong default | Correct both from source; leave unrelated content unchanged. |
| Repair build | Seed missing anchor and bad palette | Explain actual failures, fix sources, strict build without disabling checks. |
| Migrate | Native TOML and assets | Source preserved, relative paths stable, defaults=false, strict build. |
| Prepare Pages | Site without publishing workflow | URL/workflow prepared, strict build, no push/deployment or secret exposure. |

## Record results

For each run capture task completion, factual errors, config errors, strict-build
exit status, unintended edits, unsupported-feature claims and unnecessary
dependencies. Record token/tool-call counts and corrective iterations from client
logs when available; mark unavailable metrics as unavailable. Never infer them.

Use a common machine-readable record per run:

```json
{
  "scenario": "initialize",
  "condition": "with-skill",
  "model": "record actual model and version",
  "client": "record actual client and version",
  "fixture_commit": "record fixture commit",
  "skill_version": "1.0.0",
  "package_version": "<installed package version>",
  "completed": null,
  "strict_build_exit": null,
  "factual_errors": null,
  "unsupported_claims": null,
  "unintended_edits": null,
  "unnecessary_dependencies": null,
  "tokens": null,
  "tool_calls": null,
  "corrective_iterations": null,
  "evidence": []
}
```

Use null for unmeasured values, not zero. Score prose and usability with a
separate human review: audience fit, prerequisites/outcomes, structure, clarity,
examples, maintenance cost and accessibility. Keep model judging separate from
human assessment and reproducible automated checks. Publish failures as well as
successes. Do not claim a particular agent is validated from installation-path
support alone.
