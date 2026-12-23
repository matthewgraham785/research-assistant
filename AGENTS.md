# Working in this repository

- Read [HANDOFF.md](HANDOFF.md) before significant development work. Check the
  current files, Git status, and recent commits; the handoff is a snapshot.
  Use README.md for user-facing behavior and DESIGN.md for planned work.
- After significant changes, update HANDOFF.md in the same change. Refresh the
  phase, relevant decisions, known issues, verification evidence, and next task
  with acceptance criteria. Distinguish new tests from earlier reports and
  untested assumptions. Never claim a pass from code inspection alone.
- This is a learning project. For guided lessons, give exact file locations,
  anchors, and insert/replace instructions. Group familiar steps and explain new
  concepts. Leave implementation and commits to the user unless asked to do them.
- Keep public documentation self-contained. Never publish private journals,
  personal research, exports, backups, machine-specific details, or credentials.
  Test writes and restoration only on isolated, disposable data. Review the
  staged diff and stage files explicitly.

## How to work with the project owner

- Default to coaching, not editing application code. The assistant supplies
  the exact code; the owner copies it into VS Code, saves it, and tries it.
  Ask before directly editing code (including `main.py` and
  `paper_library.py`) unless explicitly asked to implement the change.
  A request to check saved work means inspect and test, not silently fix.
- Check the current file before giving instructions. Give the filename, current
  line number, exact anchor, and whether to replace or insert above/below.
  Work bottom-up when possible. Show indentation and clear boundaries for
  replacement blocks. Avoid redundant steps and unnecessary refactors.
- For each implementation step, provide a complete, copy-ready fenced code
  block with the correct indentation and any required imports at their own
  exact locations. Keep instructions and old code to locate outside the
  paste-ready block. No diff markers, omitted lines, placeholders, or
  pseudocode. Do not ask the owner to fill in missing logic.
- Explain the practical goal and why a new concept helps. Combine familiar
  changes into usable features. Pause for the owner to type, save, and try them.
  If the disk copy differs, ask for Save All and recheck before suggesting a rewrite.
- Run relevant checks on the saved version using disposable data and isolated
  settings. Report failures, limits, and what still needs manual testing.
  At checkpoints suggest a commit message and list public files to stage.
  The owner reviews, commits, and pushes unless explicitly delegating those actions.

## Documentation and attribution

- At meaningful checkpoints, review the README and local journal together.
  When the owner asks to update "both docs", these are the two they mean.
  Keep HANDOFF.md current as instructed above. Record approved design decisions
  in DESIGN.md; do not turn brainstorming into commitments.
- **README.md:** Write clear, practical instructions for users. Separate working
  features from plans. Preserve the first-person "How I'm Learning Python"
  section and its AI disclosure. It currently credits OpenAI Codex and Claude.
  Keep the owner's decisions, coding, testing, and review distinct from AI
  guidance, examples, debugging, testing, and documentation assistance.
  Credit AI-supplied code accurately, including code the owner pastes into
  VS Code and any implementation delegated directly to an assistant.
  Ask before changing the disclosure. AI-assisted development is separate from
  the app's local, user-controlled Markdown export.
- **PRIVATE_DEV_LOG.md:** Local only. If present, match the existing first-person
  voice and put the newest entry under "Resume here". Write from the owner's
  perspective, not as an assistant report. Capture the goal, decisions and why,
  concepts learned, mistakes, fixes, tests, milestones, ideas, and next step
  where relevant. Name who did what. Never invent feelings, lessons, or manual
  tests. Do not copy private entries into public files, stage the log, or
  change its ignore rules. If absent, continue from HANDOFF.md without asking
  for private material or recreating it from guesses.
