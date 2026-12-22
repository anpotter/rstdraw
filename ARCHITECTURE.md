# `rstdraw` Architecture

`rstdraw` is a standalone, zero-dependency Python 3 and Tkinter implementation of core Rhetorical Structure Theory (RST) annotation workflows modeled on Mick O'Donnell's `RSTTool` (3.43), extended with experimental relational proposition and logical replay exports.

This document outlines the codebase structure, state model, and design constraints so human contributors and AI coding assistants can navigate and extend the project safely.

---

## Design Principles & Constraints

* **Zero External Dependencies:** The application relies strictly on the Python 3 standard library (`tkinter`, `xml.etree.ElementTree`, `dataclasses`, etc.). Do not introduce third-party GUI frameworks, XML parsers, or external packages.
* **Cross-Platform Native Compatibility:** All UI widgets, font sizing, and file dialogs are written for standard Tkinter across macOS and Windows without platform-specific binary wrappers.
* **Separation of Model and View:** Underlying `.rs3` tree data (segments, spans, multinuclear groups, and relations) is maintained independently from canvas rendering state (such as dynamic segment numbering or collapsed subtrees).
* **`.rs3` Format Compatibility:** Saved files remain compatible with standard `.rs3` XML schemas used by `RSTTool` and `rstWeb`.

---

## Module Map & Directory Layout

| Path | Responsibility |
| :--- | :--- |
| **`src/main.py`** | Application entry point. Initializes the root Tkinter window, top-level menus, keyboard shortcuts, export actions (`_export_relational_proposition`, `_export_replay`), and the default export directory helper (`_rp_exports_dir()`). |
| **`src/rst_state.py`** | Central application state, constants (`APP_NAME`, `APP_VERSION`), in-memory representation of RST document trees, undo/redo stacks, and active relation sets. |
| **`src/rst_io.py`** | File input/output handlers. Parses and serializes `.rs3` XML files, imports plain text for segmentation, and loads/saves custom relation set definitions from `relation-sets/`. |
| **`src/rst_tabs.py`** | Manages the tabbed workspace interface (Text/Segment editing, Structuring canvas, Statistics/Export views) and view-level toggles such as dynamic segment numbering. |
| **`src/rst_structurer.py`** | Core interactive diagramming engine. Handles Tkinter canvas layout, node/arc geometry, drag-and-drop linking, relation assignment dialogs, and subtree collapse/expand behavior. |
| **`src/rst_pycrst.py`** | Experimental analytical engine. Derives `pycrst`-style relational propositions (`rel(satellite, nucleus)`, multi-satellite `convergence(...)` grouping, orphan segment handling) and generates executable Python logical replay scripts (`project_to_replay` -> `<stem> replay.py`) via post-order tree traversal. |
| **`relation-sets/`** | Bundled `.rel` relation set definitions loaded by default when opening or saving relation sets. |
| **`rp_exports/`** | Default output directory (gitignored) created on demand for relational proposition and logical replay exports. |

---

## Core Data & Rendering Flow

1. **Document State (`rst_state.py`):** An RST analysis is stored in memory as a collection of elementary discourse units (segments) and higher-level structural nodes (spans and multinuclear relations) linked via parent-child references and relation labels.
2. **Persistence (`rst_io.py`):** Reading or saving an analysis translates directly between the in-memory state objects and standard `.rs3` XML `<header>` and `<body>` elements. View-only flags (like display numbering) do not mutate underlying segment text strings in the `.rs3` output.
3. **Interactive Canvas (`rst_structurer.py`):** Whenever the tree state changes, the structurer recalculates hierarchical node coordinates and redraws text boxes, nuclearity markers, and relation arcs on the Tkinter canvas.
4. **Analytical & Replay Exports (`rst_pycrst.py` & `main.py`):** Reads the finalized tree structure without mutating it to export either declarative relational propositions or runnable Python replay scripts (`<stem> replay.py`) into `rp_exports/`.

---

## Guidelines for Extending `rstdraw`

* **Adding Analytical Exports:** Place new tree-traversal or export routines in standalone modules (following the pattern of `src/rst_pycrst.py`) rather than coupling them to canvas drawing code in `src/rst_structurer.py`.
* **Modifying Canvas Interaction:** Ensure any new mouse bindings or selection modes in `src/rst_structurer.py` cleanly reset transient interaction state when switching tabs or loading a new file.
* **Preserving Legacy Workflows:** Before altering core linking or nuclearity rules, verify compatibility with standard Mann & Thompson RST tree constraints (single-rooted trees, valid nucleus-satellite vs. multinuclear attachments).
