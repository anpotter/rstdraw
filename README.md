# rstdraw v0.3.0

**rstdraw** is a Python 3 / Tkinter implementation of core Rhetorical Structure Theory (RST) annotation tools, based on Mick O'Donnell's classic **RSTTool** [0.1.3]. It runs on macOS, Windows, and (hopefully) Linux using only Python's standard library—no third-party packages or compiled binaries required [0.1.3].

* **Author:** Andrew Potter, with Google AI (December 2026) [0.1.3]
* **Support & Bug Reports:** anpotter@icloud.com *(Please direct questions and bug reports regarding rstdraw to Andrew Potter)* [0.1.3]

---

## Features

* **Graphical user interface:** Self-contained desktop workspace built with standard-library Python and Tkinter.
* **Mann & Thompson compliant RST analyses:** Full support for mononuclear (`rst`), multinuclear (`multinuc`), and span-based rhetorical trees [0.1.3].
* **RS3 file format:** Reads and writes classic `.rs3` / `.rst` XML files, `.rel` relation files, and plain `.txt` files [0.1.3].
* **Relational proposition export:** Generates and saves `pycrst`-compatible relational propositions (`File → Save Relational Proposition...`), supporting `convergence(...)` grouping and optional indented formatting.

* **Text import and segmentation (`Text` tab):** Interactive click-to-segment (`//`), Edit mode, automatic sentence and paragraph splitting, custom delimiter splitting, and optional live segment numbering on the diagram canvas.
* **Graphical link and relation assignment (`Structurer` tab):** Point-and-click canvas workflow for linking, span insertion, unlinking, and multi-level Undo/Redo [0.1.3].
* **Collapse/expand function:** Fold and unfold subtrees to inspect macro-level structure or local detail [0.1.3].
* **Relation set management (`Relations` tab):** Add, delete, rename, reorder, load, and save `.rel` relation inventories [0.1.3].
* **Sample RST analyses:** Includes ready-to-open example analyses in the `examples/` folder [0.1.3].
* **Basic statistics (`Statistics` tab):** Relation frequency and percentage distribution summary [0.1.3].
* **Visual Quick Start Guide (`QUICKSTART.html`):** Offline browser walkthrough covering setup across Windows, macOS, and Linux [0.1.3].

### Omitted Features (vs. Classic RSTTool)

`rstdraw` focuses on core annotation, tree-building, and proposition export workflows. The following classic RSTTool features are not included:

* Schemas [0.1.3]
* PostScript / graphical tree export [0.1.3]
* Corpus search / concordancing [0.1.3]

---

## Platform Support

* **macOS & Windows:** Tested directly on macOS (Apple Silicon) and Windows 11 using standard Python 3 installations (Python 3.10+ with built-in Tkinter) [0.1.3].
* **Linux (Untested):** A `run_rstdraw.sh` launcher is included, as pure Python 3 and Tkinter should run identically on Linux once the system Tk package (e.g., `python3-tk` on Debian/Ubuntu) is installed [0.1.3]. However, the author does not currently have access to a Linux environment for testing; Linux users are welcome to try it and open an issue or reach out to collaborate on any platform-specific adjustments [0.1.3].

---

## Folder Structure

```text
rstdraw/
├── Install_rstdraw.command # macOS 1-click app bundle setup
├── Install_rstdraw.vbs     # Windows 1-click shortcut setup
├── QUICKSTART.html         # Visual offline setup guide
├── run_rstdraw.command     # macOS double-click / Terminal launcher
├── run_rstdraw.sh          # Linux / Unix shell launcher
├── run_rstdraw.bat         # Windows double-click / Command Prompt launcher
├── README.md               # This guide
├── LICENSE.txt             # rstdraw & original RSTTool license notices
├── src/                    # Python 3 source code
│   ├── main.py
│   ├── rst_state.py
│   ├── rst_io.py
│   ├── rst_pycrst.py
│   ├── rst_tabs.py
│   ├── rst_structurer.py
│   └── rst_undo.py
├── relation-sets/          # Standard .rel relation inventories
└── examples/               # Sample .rs3, .txt, and .rel files
