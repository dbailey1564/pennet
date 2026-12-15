# PenNet by Silent Siren

## Engineering status — 2026-12-15

Lin reported matching commits on main and GitHub at `c42b00e`. Eight local files still need review. This snapshot predates publication of this document and requires manual updates.

| Check | Last reported result |
| --- | --- |
| Development host | Lin, Debian 13 |
| Working directory | `~/Development/marketsys-pen-routing` |
| Repository | [dbailey1564/marketsys-pen-routing](https://github.com/dbailey1564/marketsys-pen-routing) |
| Working tree | 6 modified, 2 untracked, 0 staged |
| Toolchain | Arduino CLI 1.5.1 and RAK RUI3 4.2.4 verified December 14 |
| Build | Environment-check sketch passed. Current controller and node changes remain unverified. |
| Hardware | No DAPLink or USB serial device detected December 14. No firmware uploaded during that check. |

The owner relayed the December 15 Lin report. The Windows PenNet Workspace recorded the December 14 checks. The eight outstanding files are outside the recorded commit.

## Next milestone

1. Inventory the eight files and review diffs while preserving local work. Check controller and node firmware, addressing, startup recovery, serial controls and LED tests.
2. Compile both targets with the pinned tools. Record failures and distinguish simulation from physical tests.
3. Check P10 → P20 → P20 → P30. The repeat should clear P10 and flash P20 green for HOLD_OPEN. The final advance should leave P20 solid blue for LAST and P30 solid green for ACTIVE.
4. Review results before committing firmware or flashing devices.

## Updating this handoff

At each milestone, record date, host, branch, tested code revision, observed remote revision, pending changes, test results, blockers and next action. Identify uncommitted code used in tests. Distinguish the tested revision from the later documentation commit.

Publish only the reviewed status update separately from unfinished changes. Verify the GitHub copy after publishing. Read the current repository copy before reporting status. Omit credentials and raw session logs.
