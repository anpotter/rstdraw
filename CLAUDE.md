# AI Assistant Instructions for `rstdraw`

Refer to `ARCHITECTURE.md` in the repository root for full module responsibilities and data flow.

## Core Constraints
- **Zero External Dependencies:** Use Python 3 standard library modules only (`tkinter`, `xml.etree.ElementTree`, etc.). Never add third-party packages.
- **Cross-Platform Tkinter:** Ensure UI layout, fonts, and file dialogs work cleanly on both macOS and Windows.
- **Separate Model & View:** Keep `.rs3` tree state (`rst_state.py`) decoupled from display-only canvas toggles (`rst_tabs.py`, `rst_structurer.py`).
- **Isolate Analytical Extensions:** Place new tree traversals or exports in dedicated modules like `src/rst_pycrst.py` rather than inside UI/canvas files.
- **Preserve `.rs3` Compatibility:** Maintain valid `.rs3` XML structure and standard Mann & Thompson RST tree constraints.
