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
