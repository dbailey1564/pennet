# PenNet by Silent Siren

**PenNet** is the product. **Silent Siren** is the company. **PenNet Interface**
connects the product to independent auction software. Use these names in every
active and future project, subdirectory, GitHub repository and deliverable.

Use `PenNet` in prose and display names, and `pennet` in lowercase paths and
commands. Retire MarketSys and Market Systems as branding. Identify an external
system accurately when required for integration. Keep original third-party
credits, released artifacts, checksums and evidence intact.

## Where to start

- [Python command reference](PenNet-Python-Command-Reference.md) and [interface specification](interface-protocol-specification.md)
- [Editable PenNet schematic](../hardware/librepcb/pennet-node/README.md) and [alpha board](../hardware/alpha-pcb/README.md)
- [PenNetBench](../libraries/MarketSysBench) and [integration handoff](engineer-integration-handoff-073.md)
- [Binary input](../scripts/pennet_enter_binary.py) and [new auction](../scripts/pennet_new_auction.py). The latter clears routing state. Its default output is `pennet-test-session.json`. Use `--state-file` to select an existing integration path.

The original script names remain forwarding commands. Lin's PenNet workspace,
COBOL lab, tool and backup aliases point to the existing locations. The old
library path, board address macro, original CAD component IDs, COBOL copybook
and on-device protocol strings are compatibility identifiers. Change them only
with their consumers and regression tests. Dated engineering snapshots, PDFs,
previews, saved measurements, manifests and packages record earlier revisions.
Use the maintained sources above for new publications. Inspect regenerated
drawings, embedded labels and archive members before distributing them.

## Checks for contributors

Apply the rule to templates, new repositories, clones and worktrees. Bring
the root instructions, naming check and GitHub workflow forward when creating
another PenNet repository. In a new repository, review the initial tree before
using it as a baseline. Check any nested instructions for conflicts.

From the repository root, run `python3 scripts/check_naming.py` after staging.
This compares the actual index to HEAD. To opt in on a new clone, check for
existing hooks first. If no custom hooks are configured, run
`git config --local core.hooksPath .githooks`. Otherwise chain the check from
the existing pre-commit hook.

The check traverses Git paths at every depth. It rejects new legacy names in
file or directory names, new or duplicated legacy text lines and missing
product/company declarations. Matching existing lines are specific to a path.
The device macro and library path may move within the same file up to their
existing counts. A single dated recovery reference is checked by its exact
line digest and location.
A new file may use an established compatibility directory, without introducing
the old name in its own path components or content. GitHub runs the check on
pushes and pull requests. Binary contents, untracked files and external service
settings need separate review. Keep private recovery material outside Git.
