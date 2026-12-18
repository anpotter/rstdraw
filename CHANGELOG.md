Changelog

All notable changes to rstdraw will be documented in this file.
The format is based on Keep a Changelog,
and this project adheres to Semantic Versioning.

[Unreleased]


 - 2026-12-18


Added

• Relational proposition export: Added pycrst-style relational proposition generation and saving (src/rst_pycrst.py), supporting mononuclear relations, convergence(...) grouping for shared-nucleus satellites, optional indented pretty-printing, and status reporting for skipped orphan segments.
• Optional segment numbering: Added a Number segments toggle checkbox on the Segment tab (src/rst_tabs.py) to dynamically display 1-based segment numbers on the diagram canvas (src/rst_structurer.py) without modifying underlying .rs3 text.
• Examples: Added new sample RST analyses to the examples/ directory.

Changed

• Examples: Updated an existing sample analysis in examples/ to match the original Mann & Thompson analysis.
• Versioning: Simplified release versioning to clean semantic versions (v0.3.0).

[0.2.0-alpha] - 2026-12-12


Added

• Initial pure-Python 3 and Tkinter port of Mick O'Donnell's RSTTool (v3.43) using only Python's standard library.
• Graphical RST tree editor supporting mononuclear and multinuclear relations, span nodes, collapse/expand subtrees, and undo/redo.
• Text segmentation and editing tab with sentence, paragraph, custom-delimiter, and click-to-split/merge controls.
• .rs3 file import/export, relation set editor (relation-sets/), basic relation statistics, cross-platform launchers, and QUICKSTART.html.