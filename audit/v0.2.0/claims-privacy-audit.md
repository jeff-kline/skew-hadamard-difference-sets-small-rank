# A2 release audit, skew-hadamard-difference-sets-small-rank v0.2.0 (candidate), 2026-12-09

Verdict: PASS WITH FIXES. Two blocking fixes (B1, B2), both mechanical; no mathematical or cross-document inconsistency found in the claims themselves.

Method (all verified by me unless marked): label numbers from build/main.aux and pdftotext of paper/main.pdf (16 pages; paper/main.pdf is byte-identical to build/main.pdf, build log has 0 Warning/Overfull/undefined). Diffed paper/main.tex and README against v0.1.0 (gh api tag copies). Re-ran code/status_map.py 19, code/restricted_isotropy.py and code/restricted_kernel.py with <venv python> -I (nice 19; 23 s, <1 s, 27 s CPU) and diffed with evidence/. Did not re-run poly_screen.py / f3_isotropy.py / family_identities.py (unchanged scripts; their pinned logs and checks.tsv descriptions were read).

## Findings

B1. BLOCKER. evidence/status_map.log:47-49. The pinned log ends with shell `time` output:
`real 23.40` / `user 23.35` / `sys 0.03`. status_map.py does not print these (grep of the script; fresh run differs from the log by exactly these three lines). `make verify` therefore reports DIFF for status_map.py and exits nonzero, so "ALL MATCH" cannot be claimed. The v0.1.0 log has no such lines; the other nine logs are clean (restricted_isotropy and restricted_kernel reproduce byte for byte). Fix: delete lines 47-49 (the log should equal `code/status_map.py 19` stdout; regenerate without `time`), then re-freeze MANIFEST.

B2. BLOCKER (claim without a record). paper/main.tex:155 (Novelty paragraph, "A further search through 9 December 2026, which also covered aiXiv and Hexagon, found no earlier statement of Proposition 5.12, Corollaries 3 and 4 or Theorems 5 and 6") and README.md:31 ("a further search through 9 December 2026 found none of ..." followed by the link [Prior-art search](../p1/search-log.md)). audit/p1/search-log.md and audit/p1/release-0x-prior-art.md end at the 2026-12-08 pre-public rescan; nothing in audit/p1 mentions Proposition 5.12, Corollary 3/4, Theorems 5/6, or a 9 December run (grep). The README link therefore leads to a log that does not support the sentence. Fix: add the 9 December P1 entry (queries, controls, verdicts, gaps) to audit/p1/search-log.md before freeze, or, if the search was not run, remove the sentence from paper and README. Also update ADMISSION P1 row (below).

F1. FIX. README.md:25. Item 1 is headed "Rank at most four (principal result, Theorem 1)". After v0.2.0 the headline result is rank at most five (README intro bullet 1, abstract, Theorem 5). Item 5 is the new one. Suggest "Rank at most four (Theorem 1)" and drop "principal result" (or say "principal result of version 0.1.0"). The author-approved prose (audit/prose/APPROVED-prose-v0.2.0-2026-12-09.md) says items 1 to 4 are unchanged, so this needs author OK.

F2. FIX. CORRECTIONS.md:9. "two checks at p=3, code/restricted_isotropy.py and code/restricted_kernel.py": restricted_kernel.py also runs p=7 (log section E), Paley sign-function controls and the v0.1.0 full-kernel reproduction; README:81 and checks.tsv say p=3 and p=7. Suggest "two checks, at p=3 and (restricted_kernel.py) p=7". Same entry: it lists what was updated but not (a) the new sentence in Remark 5.11, (b) the rewritten open questions (item 1 to 3; "rank five in general" removed), (c) that the abstract no longer states the C_{p^s}^3 x C_{p^t}^2 family and Corollary 2 (the README and paper body still state them; not a withdrawal). Worth one sentence, since the section is the change record.

N1. NIT. README.md:85 (Theorem 6 row): "Proved on paper from Theorems 4 and 5 and Corollary 3, using the equal-factor theorem". The proof of Theorem 6 (paper Section 5.4) also uses Theorem 1 (ranks at most four) and Proposition 3.5 and Remark 3.6. Suggest "from Theorems 1, 4 and 5, Corollary 3 and Proposition 3.5". Not stronger than the paper, only incomplete.

N2. NIT. README.md:63 and CITATION.cff abstract say the equal-factor theorem is "of Camion and Mann, which we cite through Salazar-Lazaro". The paper (Section 1.1 after Theorem 6) adds "and have not compared with the original". README is slightly weaker on that disclosure; consider adding the clause in README:63.

N3. NIT. README.md:7,9 and CITATION.cff:11-14 still point to the v0.1.0 DOI/release as the badge and the first identifier while `version: 0.2.0`. Intended for a candidate (README status line and citation paragraph say so); must be replaced by the v0.2.0 version DOI after admission. Confirm CITATION.cff identifier description ("Version 0.1.0") is updated then.

N4. NIT. MANIFEST.sha256 is the v0.1.0 manifest (75 entries; README.md hash differs, no code/restricted_*.py, evidence/restricted_*.log, audit/prose v0.2.0 files, main.pdf hash differs). Regenerate at freeze (after B1).

N5. NIT. audit/README.md does not misstate v0.2.0, but it has no v0.2.0 rows (reviews of Section 5.4, the 9 December P1 scan, the v0.2.0 prose approval) and does not link audit/prose/APPROVED-prose-v0.2.0-2026-12-09.md. Its P1 row ("No earlier statement of Theorems 1 to 4, Proposition 5.10 or Corollaries 1 and 2") and Prose row ("approved ... 8 December 2026") are true of v0.1.0 only; extend them once B2 is resolved.

## Check 1: claim consistency (all agree unless listed above)

Label map (aux): Theorems 1 rank4, 2 family, 3 rank5 (a1+a4<=alpha-1), 4 rank6, 5 rank5b (only C_p^5), 6 rank6b; Corollaries 1 p^7, 2 two orders, 3 rank-four quotients, 4 C_{p^2}^k x C_p; Proposition 5.10 criterion, 5.12 quotient criterion (Section 5.4); Remarks 5.7, 5.11, 5.14 (restricted isotropy), 5.15 (elementary controls); Section 8 open questions. README, CORRECTIONS, CITATION, checks.tsv use these numbers correctly (README:76-87 table, checked row by row against the paper's proofs).
- Rank-five claim: abstract, 1.1, Fig. 1 caption ("Theorems 1 and 5"), README bullet 1/item 5/table text, CFF abstract all say only C_p, C_p^3, C_p^5 in rank at most five.
- Rank six: the three groups C_{p^2}^3 x C_p^3, C_{p^3}^2 x C_{p^2} x C_p^3, C_{p^3}^2 x C_{p^2}^3 x C_p (orders p^9, p^11, p^13) agree in abstract, Theorem 6, README bullet 4/item 5, CFF; Prop 5.12 "excludes none of the three" appears in paper, README:63, and Section 8, and I confirmed with status_map classification code that (3,3,2,1,1,1), (3,2,2,2,1,1) and (2,2,2,1,1,1) are not excluded by Theorems 1-4, 5.10 or 5.12.
- Figure 1 vs README table 1 vs evidence/status_map.log: every column agrees (p^7: 2/0; p^9: 1/2; p^11: 5/4; p^13: 4/9; p^15: 13/16; marks per row match the E/T/P/Q/O counts). Correction text (12 not 11 at p^13: 1+2+9) matches the v0.1.0 log (r5:1, r6:2, r7:9). README table 2 matches the "Rank <= 6" block (open cells: p^9 s=2, p^11 s=3, p^13 s=3; total 3).
- "17 of the 74 groups of order at most p^17": Q column sums 1+1+3+3+9 = 17 for m=9..17; open now 2+4+9+16+26 = 57; 57+17 = 74. Correct.
- p^11 exponent-p^3 story (three settled by Theorems 1,2,3; C_{p^3}^2 x C_{p^2}^2 x C_p settled by 5; C_{p^3}^2 x C_{p^2} x C_p^3 open) agrees in Corollary 1 paragraph, Section 8 item 1, README:28,63.
- checks.tsv descriptions match scripts and logs: restricted_isotropy.log (40 lines, 164 rows, dim 20, isotropic for q_W; Remark 5.14 groups (3,3,3,2,1,1) and (4,4,3,2,1,1) = C_27^3 x C_9 x C_3^2 and C_81^2 x C_27 x C_9 x C_3^2); restricted_kernel.log sections A-E (Paley controls, additivity, v0.1.0 kernels dim 20/86/50/63 with Gram ranks 0/51/0/9, restricted ISOTROPIC where 5.12 applies, controls not isotropic, p=7 isotropic). poly_screen description (first group excluded by Corollary 3) is consistent with (3,3,2,2,1) being "Prop 5.12 only" at m=11. No `restricted_*.log` carries timing or path text. Only status_map.log is bad (B1).
- README math rendering (check 3) and privacy (check 4): see below.

## Check 2: staleness

Searched README, CITATION.cff, CORRECTIONS.md, checks.tsv, PLAN.md, Makefile, audit/README.md and paper/main.tex for: "rank at most four" as top result, "rank four", C_{p^3}^2 x C_{p^2}^2 x C_p open, "Theorems 1 to 4" lists, "eight", "fourteen", old counts 3/5/11/19, section numbers.
- Only F1 (README:25 "principal result") is stale in README. README "Theorem 1, rank at most four" table row and the Theorem 1 text are correct as they stand.
- "Theorems 1 to 4" survives in README:31, 35 and in paper Fig. 1 legend/Novelty paragraph: all intentional (legend defines the square mark; novelty sentence is extended by the 9 December clause).
- Old counts 3/5/11/19 appear only in CORRECTIONS.md:11 as the intended correction record.
- C_{p^3}^2 x C_{p^2}^2 x C_p "open" occurs nowhere now (paper Section 8 and README say settled).
- "fourteen-page" and "eight checks" occur only in ADMISSION.md/VERIFICATION.md (historical; see list below). Paper is 16 pages; checks.tsv has 10 data rows.
- Section numbering: new material is subsection 5.4, so Sections 6, 7, 8 and all README section references (Section 8, Remarks 5.7/5.11/5.14) are unchanged and correct. Paper's "proof is in Section 5.3" for Corollary 2 is correct.
- Paper: no residual v0.1.0 text found in abstract, 1.1, Figure 1, Section 8 (Section 8 item "Rank five in general" correctly removed). Title-page date is "Version 0.2.0, 9 December 2026" and carries no DOI (consistent with candidate).

## Check 3: README rendering (gh api markdown, mode=gfm)

Source $...$ spans (inline code stripped): 156. Rendered js-inline-math: 156. `<pre lang="math">`: 0. Leftover literal `$` in rendered text: 0. Backslash-punctuation (\, \; \! \: \{ \}) inside math: none (the set braces use \lbrace/\rbrace). Letter or digit immediately after a closing $: none; before an opening $: none. No line with an odd number of $. Script: A2/check_math.py; rendered output: A2/readme.html. PASS.

## Check 4: privacy

grep over all tracked-type text files (README, CITATION.cff, CORRECTIONS, ADMISSION, VERIFICATION, Makefile, checks.tsv, code/*.py incl. the two new files, evidence/*.log, paper/main.tex, audit/**) for home paths, temp paths, /tmp, <user>, e-mail addresses, "lane", "trap", L1/L2, S1/S2, scratchpad, dispatch, and the PDF metadata/strings: no personal e-mail, no local absolute path, no username. Hits are historical or benign: audit/** uses "<scratchpad>"/"<workspace>" placeholders (already documented in audit/README.md), audit/p1/search-log.md says "dispatch 22/24" (released in v0.1.0), "S1/S2" in audit reports are item labels, `L0` in code is a variable. The two new code files and the new prose files are clean. PLAN.md (contains lane names L1-L4 and a ~/Documents path) exists on disk but is listed in .gitignore, is not in MANIFEST.sha256, and was absent from the v0.1.0 tag; keep it out of the commit. PDF author is "Jeffery Kline" only (intended).

## Check 5: checks.tsv vs scripts/logs

See Check 1 bullet; result: all ten descriptions match, except that the status_map pinned log is polluted (B1). Fresh runs: status_map.py differs only by lines 47-49; restricted_isotropy.py identical; restricted_kernel.py identical.

## What ADMISSION.md and VERIFICATION.md must change for v0.2.0

ADMISSION.md (currently the v0.1.0 admitted record):
1. Header verdict/version/date: new version 0.2.0 and its date; keep v0.1.0 admission as history (do not overwrite the v0.1.0 tag commit d6e96e9... and DOI 24973196 facts; add the v0.2.0 tag commit, GitHub publish time, Zenodo version DOI, concept DOI 24973195, zipball size and SHA-256 and Zenodo MD5 once archived).
2. P1 row: add the 9 December 2026 scan (arXiv, Zenodo, OpenAlex, GitHub, aiXiv, Hexagon) and statements searched: Proposition 5.12, Corollaries 3 and 4, Theorems 5 and 6 (needs B2 record). Keep the equal-factor caveat (cited through Salazar-Lazaro, original not read).
3. A1 row: author approval of the v0.2.0 prose on 2026-12-09 (audit/prose/APPROVED-prose-v0.2.0-2026-12-09.md); the post-drafting audits of Section 5.4 (list the A-lane reviews and dispositions, including this A2 audit and fixes B1, B2, F1, F2); update the claim list (rank five, three rank-six groups, C_{p^2}^k x C_p, 17 of 74).
4. R1 row: "75 listed files" -> new manifest count; "eight checks" -> ten checks; "fourteen-page PDF" -> sixteen-page; new PDF SHA-256; clean-extraction `make verify` result `ALL MATCH` for all ten checks (only after B1 is fixed).
5. Obstacle/Reach paragraphs: replace the v0.1.0 obstacle/reach text with the v0.2.0 ones (obstacle: v0.1.0's open questions, rank five in general and whether Proposition 5.10 is necessary; reach: rank five settled, 17 of 74 open groups to p^17, one p^11 group closed). Record the owner's reach decision wording as PLAN.md does for v0.1.0.
6. Freeze paragraph: candidate commit hash and any re-freeze; the correction to the v0.1.0 figure (12 not 11 at p^13) cross-referenced to CORRECTIONS.md.
7. Site entry line (site blurb version/number format: no thousands separators) once updated.

VERIFICATION.md:
1. "There are eight checks" -> ten; add bullets for restricted_isotropy.py (Remark 5.14, F_3^4, 40 lines, dim 20, isotropic for q_S) and restricted_kernel.py (independent program: Paley controls, weight additivity, v0.1.0 kernels reproduced, restricted kernels isotropic where Proposition 5.12 applies, p=3 and p=7; about 27 s on one core).
2. status_map bullet: classes now include Proposition 5.12 (E/T/P/Q/O), "Theorems 1 to 4, Proposition 5.10, Proposition 5.12"; the separate Prop 5.10 checker agreement (685 partitions, m<=17) is a v0.1.0 fact: say so or re-run for 5.12 if a claim is made.
3. "the first seven check instances at p=3, and the last applies the stated hypotheses of Theorems 1 to 4 and Proposition 5.10" -> recount: eight instance checks at p=3 (plus p=7 in restricted_kernel) and the status_map enumeration, which now also applies Proposition 5.12.
4. "fourteen-page PDF" -> sixteen-page; new rebuild date and SHA-256 of the rebuilt PDF; "On 8 December 2026 `make verify` printed ALL MATCH for all eight checks" -> v0.2.0 date and ten checks; refresh toolchain versions if they changed; the postpublication reading-copy sentence and its SHA-256 are v0.1.0-specific (replace after the v0.2.0 DOI exists).
5. Note numpy is required by restricted_kernel.py (already covered by "Python 3 with NumPy").
