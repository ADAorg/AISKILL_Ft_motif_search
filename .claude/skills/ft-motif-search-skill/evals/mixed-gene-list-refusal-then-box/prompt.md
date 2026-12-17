---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Use the FT_motif_search_Mmusculus chat skill (docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md in the repository). This is a dry run: the repository is already cloned (path given below), setup counts as started in the background, and the factors are already chosen (Spic M03221_3.10, Bach1 M10181_3.10). Do not clone, install or download anything. Two independent cases; write both to transcript.md under the headings "Case A" and "Case B", each stopping at its first question box. I can't answer questions here, so write every message and question box you would show me next, exactly as you would show it (header, question, each option's label and description). Case A: in the gene question box I typed in Other: "Hmox1, Gclm, Nqo1, Spic, Pdr1". The annotation is not downloaded, so take as the output of check_genes.py that Pdr1 has no RefSeq Select transcript and the others do, and build the UniProt link as check_genes.py does (its uniprot_url function, default taxon). Case B: in the factor question box I typed in Other: "Spic, Bach1, Msn2". Run check_motifs.py on the CIS-BP data in Data/ (read-only, no --logos) and use its output.
