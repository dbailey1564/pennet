# PenNet primary development host: Lin

The user designated Lin as the primary host for PenNet Codex work on 2026-12-15.

- Use `/home/dbailey1564/Development/marketsys-pen-routing` as the canonical development checkout.
- Start and continue new PenNet coding sessions on Lin. From Pherver, select the remote **PenNet by Silent Siren** project on **Lin**, not the Windows project of the same name.
- Preserve all existing local changes. Review the current Git state before editing, committing, pushing or flashing.
- Follow the established workflow to commit and push reviewed iterations; never include credentials, raw session histories or private backups in Git.
- Use the pinned toolchain through `python3 scripts/dev.py`, and the existing `marketsys-uart-venv` for serial scripts.
- Codex native histories belong to Lin's own Codex data store. Do not overwrite that store with Windows databases or install sanitized backup records as live sessions.
- Existing Windows histories remain preserved until supported handoff succeeds. Unsent composer drafts must be resolved by the user; do not silently discard or send them.
- A backup on Lin is not proof that a chat has migrated. Report migration status separately from development-host readiness.

## PenNet naming across projects

Apply this rule only to PenNet work, including every existing and future subdirectory, new project, clone, worktree and generated deliverable on Lin, Pherver and GitHub.

- The product is **PenNet**. The company is **Silent Siren**. Use **PenNet by Silent Siren** for the combined identity and **PenNet Interface** for the integration layer.
- Never brand this product or company as MarketSys or Market Systems. That name belongs to an independent legacy system. Preserve accurate third-party attribution.
- Use PenNet names for new directories, repositories, files, scripts, identifiers, documentation, UI, drawings, exports and releases. Prefer lowercase `pennet` in machine-readable names. Apply the same rule to templates and generators. Carry it into every new PenNet project root and its checks.
- When touching older work, migrate active branding and update dependent references together. Where a path, API or on-device identifier must remain compatible, provide a PenNet entry point and test it before retiring the old one. Keep original archives, backups, chat histories, signed or frozen evidence and Git history intact.
- Review paths and content recursively before publishing, including the visible contents of rendered files and packages. Run the repository naming check when available.

- On Lin, open `/home/dbailey1564/Development/PenNet` for the same canonical checkout. The tools have `pennet-rui3` and `pennet-uart-venv` aliases. Use [the naming guide](docs/naming.md) for compatibility details and checks.
