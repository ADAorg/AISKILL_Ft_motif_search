# Run records: `run_log.md` and `requested_changes.md`

**Read this when** you write the run records at the end of a run (before
packaging), or when the user asks for something outside the four questions and
it has to be logged. Script paths are from the repository root.

## `run_log.md`

Write `run_log.md` — what was run, what differs from the defaults, and anything
that went wrong. Write it on **every** run, not only when something changed: a
missing log must never be read as "no changes".

```bash
python .claude/skills/ft-motif-search-skill/scripts/runconfig.py \
    --log runs/<YYYYMMDD_HHMM> \
    --settings runs/<YYYYMMDD_HHMM>/my_settings.yaml \
    --repo <repository root> \
    --promoters re-extracted \
    --genome-check passed \
    --annotation genomic.refseq_select_mrna.gff \
    --replaced Nrf2=Nfe2l2 Foo=dropped \
    --checklist <file>
```

`--promoters` is `re-extracted` or `reused:<path to the FASTA scanned>`;
`--genome-check` is `passed` or `not available`; `--annotation` is the file
the report's summary says was read; `--replaced` lists the gene
check outcomes (`OLD=NEW`, or `OLD=dropped`); `--unticked` lists checklist items
that could not be ticked, `--checklist` is the file described below (every item, with its status). Omit `--replaced` when there are none.

Do not write the "changes from defaults" part yourself — `runconfig.py`
computes it against `SETTABLE_DEFAULTS` so the list is the same every time.
Write the log after walking the checklist at the end of `SKILL.md`, so
the checklist file reflects it; if the run stops early, still write the log with
what was done and why it stopped. After a figure change or a rescan, write it
again from the final state.

**The checklist in the log is item by item.** Write every item of the
checklist(s) walked into a small file, one per line, and pass it with
`--checklist <file>`:

```
done | Genome check passed
caveat | HTML report built — two scripts load from the web
not done | Zip built — the user did not ask for it
```

`runconfig.py` writes them as a table under "Checklist, item by item" and builds
"Checklist items not ticked" from the ones that are not `done` (a `caveat` or
`not done` line needs its reason in words, or the script refuses it). Without
`--checklist` the log says "Not checked item by item", never "None". Items given
to `--unticked` are listed too. Anything not done is also told to the user in the
reply.

## `requested_changes.md`

A register of anything the user asked for beyond the four questions, in their
own words, whether it was applied, refused, not possible here, or needs the
maintainer. Write it on **every** run, even when nothing was asked (it then
says so); a missing file must never be read as "nothing was requested". Its
"Applied" entries, for a visual change made with `restyle_sitemap.py --log`,
are written by that script itself from what it actually changed — do not
duplicate them by hand. Add everything else yourself, one entry per request (and, under each script-written
"Applied" entry, add one line saying who proposed it and quoting the user's wording):

For each request give **who proposed it**: `user's own wording` or `suggested by
the agent, accepted` (or `suggested by the agent, declined`), and when it was the
user's own wording, quote it exactly, including a shorter version they offered
(for example a title change: the title they wrote, and the shorter title they
suggested later, each quoted). Record the change as applied under the same
rule, not only the final result.

```markdown
## Refused or not possible
- "<what the user asked>" → <reason>. Locked: <setting>. Contact sara.salazar@gimm.pt.

## For the maintainer
- "<what the user asked>" → needs a code or method change, not a setting
```

For a refusal, give the setting's name and relay the message from
`runconfig.py` as it was shown. Do not log the answers to the four questions —
`my_settings.yaml` and `run_config.yaml` already hold those — and do not log
your own suggestions as the user's requests; if you suggested something and
the user accepted it, record it as *suggested by the agent, accepted*.
