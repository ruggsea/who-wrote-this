# WORKER_STATE — folder.png / label.png

Goal: two paper-cut PNGs in `assets/paper/`: `folder.png` (kraft manila folder, tab upper left,
cream sheet torn peeking out, fold line) and `label.png` (cream scalloped luggage label,
vermilion inner rule, punched hole left). Real-paper technique (Catmull-Rom ~60-90 pts/edge,
lamp shading, fibre, 1.15x cut rim + inner shadow, 3x supersample + LANCZOS, transparent, no shadow).

## Incident 2026-12-09
I first wrote my renderer at `sourcing/make_paper3.py`; a CONCURRENT worker created its own
`sourcing/make_paper3.py` (cancelled-slip + magnifier) and it overwrote mine. Do NOT touch
their file. My renderer now lives at `sourcing/make_folder_label.py` (private name).

## State — DONE
Script: `sourcing/make_folder_label.py` (run: `python3 sourcing/make_folder_label.py`).
Outputs: `assets/paper/folder.png` 862x489, `assets/paper/label.png` 917x444.
Three render passes. v3 fixes: lamp gradient weights, folder y-stretch 1.16, label rule inset 52
(the offset normal scrunches at rounded corners, so a large inset is required), gap at the punch.
Backups: `/tmp/worker-folder-label/`.

Known remaining: numeric inspection is ambiguous about a vermilion sliver crossing the punched
hole on the label. Vermilion is measured on its intended path (x=400: y 99-133 and 405-408).
Limitation: this session's read tool cannot show me images ("model does not support images").
Verification is numeric/geometric: silhouette stats, colour histograms, edge profiles, ASCII
downsample previews. Say so in the report.

Log:
