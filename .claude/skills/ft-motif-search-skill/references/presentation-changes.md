# Presentation changes the settings do not cover

**Read this when** the user asks for any change to how the site map looks
(colour, shape, text, size, lanes, layout), or asks for a change you are unsure
is analysis or presentation. Script paths are from the repository root.

The boundary is **analysis versus presentation**.

*The analysis is never touched.* That is where a motif lies in the promoter —
the site positions, strands, scores and p-values, which are the result itself —
and everything that produces them: the promoter extraction, the matrix
conversion, the RSAT calls and every parameter in them, and the hit table. It
also includes what marker size means: size must keep growing with significance
(a smaller p-value gives a larger marker), and that mapping is not changed. A
request to move a site or change what marker size means is refused exactly
like a locked analysis setting, and recorded the same way: in
`requested_changes.md`'s "Refused or not possible" section, naming which of
the two it would have touched.

*Everything else visual may be changed*, including scaling. That covers marker
shape, colour, font weight and size, labels, title, legend, figure size and
layout, the order of the promoter lanes, and making all markers or all text
larger or smaller together. The settings expose only some of these, and the
notebook does not read all of the ones they expose.

## Use `restyle_sitemap.py` first

Run it on the already-rendered `sitemap_*.svg`. It recolours a motif, hides a
gene's lane, edits the title or a label's text, sets font-weight or font-size,
and swaps a marker's shape — each new shape sized from that marker's own
existing bounding box, so a point that was bigger because it was more
significant stays exactly as big. It never writes a coordinate or a
`transform`, checks that invariant itself before writing anything, and refuses
(with nothing written) if a requested gene or motif cannot be found. Run it on
the SVG in the run directory:

```bash
python .claude/skills/ft-motif-search-skill/scripts/restyle_sitemap.py \
    runs/<YYYYMMDD_HHMM>/matrix_scan/sitemap_<name>.svg \
    --recolor Spic=#1B9E77 --hide-gene Sqstm1 --set-text title="Nrf2 network" --bold title \
    --log runs/<YYYYMMDD_HHMM>/requested_changes.md
```

It regenerates `sitemap_<name>.png` and `sitemap_<name>.pdf` from the edited
SVG (via `cairosvg`) so the three formats in the zip agree; if `cairosvg` is
not installed it says so and leaves the PNG/PDF as they were — tell the user
only the SVG changed rather than shipping formats that disagree.

It then keeps the report in step: it copies the new SVG, PNG and PDF over the
notebook's copies in `results_report/` and swaps the site map image embedded in
the HTML report (`notebook_report.html` in the run directory, and any
`*_report.html` in `results_report/`) for the new PNG (found by its id
`regulation_interaction_map-*`; no re-run of the analysis). Read its output: if a
line starts `WARN`, or you passed `--no-sync-report`, the report still shows the
old figure and the user must be told before any zip is built. Always pass the SVG
in `matrix_scan/`; the script refuses the copy in `results_report/`, which is
updated from it.

A title is given its own strip at the top of the canvas (the SVG's `viewBox`
grows upward, so no lane or marker coordinate changes) and sits above the TSS
label. A title wider than the canvas is made smaller, down to 9px, and if it is
still too wide it is wrapped onto several lines at word breaks, so any title
fits; the output says what it did. Do not ask the user to shorten a title.
`--font-size title=N` is treated as a wish, not a guarantee.

With `--log`, `restyle_sitemap.py` writes its own entry into
`requested_changes.md` from what it actually changed — do not also describe the
same edit yourself.

## When `restyle_sitemap.py` cannot do it

For a visual change it does not support (figure size, layout, promoter sort
order, a new kind of element), edit the **figure-drawing code of the notebook
copy in the run directory** instead, then run that copy again with
`quarto render`, as in step 7 of `SKILL.md`, so the figure and the report still
come from the same notebook. The repository stays untouched either way. Do not
redraw a figure outside the notebook or `restyle_sitemap.py`, and do not edit an
output by hand.

For a change applied by editing the notebook copy, there is no equivalent
self-check — the figure-drawing code can do anything, and nothing here tries to
constrain what. What keeps the boundary real is narrower and simpler: the edit
stays inside the figure-drawing cell, never touches the analysis cells (where
`hits`, `lim`, `tss_pos` or anything upstream of them is computed), and the
record of it in `requested_changes.md` is **the new cell's actual code**, pasted
in full as a fenced code block, not a prose description of it. That makes the
entry something a reader can check for themselves — nothing in it computes a
position — rather than something they have to take on trust. Name the cell or
function changed, alongside the code.

## Information the change would remove

If a requested change would remove information the figure carries, say so once
and offer a way to keep it. Circles instead of triangles, for example, drop the
strand that the triangles show by pointing up or down; filled and open circles,
or an added strand column, would keep it. Then do what the user decides.
