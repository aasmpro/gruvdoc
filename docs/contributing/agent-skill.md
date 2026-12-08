# Maintain the Agent Skill

The canonical skill is `src/deltadocs/resources/skills/deltadocs/`. Keep it and
its version metadata aligned with changes to CLI, defaults, palettes, renderer
behavior and Python requirements. Do not copy the skill into a second maintained
source tree. `skills.sh.json` declares its container for external discovery;
Hatch includes the resources in wheels and source distributions.

Before release, run the skill structure/lifecycle tests, isolated wheel smoke
checks and strict documentation build. Repeat optional skills CLI discovery and
complete-resource installation checks when changing distribution layout. Use
[the evaluation scenarios](skill-evaluations.md) for behavioral assessment and
record model runs separately from automated tests. The
[implementation report](ai-integration-report.md) records architecture and limits.
