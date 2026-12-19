# Issue #2298 — freefall

- Upstream: https://github.com/walidboulanouar/freefall/issues/2298
- Status: **triage**

## Verdict

Design issue, deliberately filed rather than patched: ChangeGate reports
changed, and changed is what tells the brain whether an action worked. On
a 1920x1080 screen a control-sized change falls under the gate's threshold
(reporter measured a 96x60 control), so _settle tells the model a click
that worked changed nothing and refuses the done written after it. Three
consumers of changed would change behaviour with any threshold fix, which
is why the reporter asked for a maintainer.

Design sketch (not applied): keep the absolute floor for full-screen
changes, but treat a change that overlaps the clicked control's rect (the
executor already knows the target) as changed regardless of pixel count -
scope the exception to the region the action touched instead of lowering
the global threshold.

## Response draft

Triage for the maintainer - sketch above; the fix changes what changed means for three call sites and needs a design decision.
