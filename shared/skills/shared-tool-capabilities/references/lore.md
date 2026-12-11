# Lore tool boundary

These are common Lore operations and baseline image observations, not a complete
inventory or allowlist. Discover current exposed tools and project configuration;
additional suitable tools may be used within the role's permissions and workflow.

## Operations and permissions

- Source-backed documentation: use available file/Git reads for the exact source
  revision; local documentation edits and commits follow the role's assigned scope.
  A docs-file write/commit/read was verified in the Lore runtime image. Remote
  push/publication and controller docs approval were not tested here.
- History/context: use supplied dispatch, PR diff and controller-provided history.
  No general SharedStore history CLI or MCP integration is configured by this
  image. If history is absent, name the missing source and request it from Nexus;
  do not query Redis directly or invent retrospective claims.
- If the mounted release/assignment uses post-merge docs gates, inspect
  `openflows-harness docs --help` and use that workflow. Source exposes `docs status`
  and `docs submit --report`; no successful submission/approval is claimed by this
  baseline probe. Missing workflow/context is a precise Nexus/operator question, not
  permission to substitute an implementation-ticket transition or self-approval.
- DOCX/PPTX/PDF/spreadsheet generation requires project-selected libraries plus
  rendering/inspection and, for formulas, recalculation where needed. Python's
  presence is not proof of `python-pptx`, `pdfplumber`, `reportlab`, `pandas` or an
  office renderer. Diagnose imports/tool availability without printing credentials.

Example: a requested PDF cannot be rendered because the needed executable is
missing. Preserve the source-linked draft, identify the required renderer and
permitted setup owner, and keep visual QA explicitly incomplete. Offer a permitted
alternative format only if it satisfies the request; do not label an uninspected
file ready because it exists. Missing authoritative source data remains unresolved.

No Slack or arbitrary external publishing operation follows from artifact creation.
Use an explicitly supplied authorized destination; preserve a draft and report
the missing delivery capability when it is unavailable.
