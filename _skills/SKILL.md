---
name: gr-witten-lecture-notes
description: Prepare, review, verify and publish academic lecture notes and reproducible computational supplements based on Edward Witten's general relativity lectures.
---

# General Relativity Lecture Notes — Editorial and Computational Guidelines

## 1. Purpose and scope

This document establishes the working standard for the lecture series in this repository. The notes are independent academic expositions based on Edward Witten's lectures on Lorentzian geometry, causal structure and general relativity. Each lecture is a self-contained scientific manuscript in English, supported by the mathematical literature and, where appropriate, reproducible symbolic, numerical and formal computations.

[Lecture 01](../lecture_01/main.pdf), *Lecture Notes on Causality, Compactness, and Global Hyperbolicity*, is the reference implementation for the editorial template, notation, level of rigor and organization. Its [LaTeX source](../lecture_01/main.tex) is the authoritative starting point for subsequent manuscripts. Its [computational supplement](../lecture_01/verification.pdf) is the reference implementation for supplementary material. Adapt the subject-specific content to each lecture; do not reproduce its section count, test count, or figures mechanically.

The principal written reference for the causality and singularity material is Edward Witten, [Light Rays, Singularities, and All That](https://doi.org/10.1103/RevModPhys.92.045004), *Reviews of Modern Physics* **92**, 045004 (2020). The corresponding video lectures provide the pedagogical sequence: [Princeton Physics 539, 2022 — lecture playlist](https://www.youtube.com/playlist?list=PLwWlDvl8lCT4ntvF7TKWMyBfxtVGWDuVQ). Consult the actual transcript or supplied lecture material for each new lecture, identify the exact video and cite it. Use additional written sources appropriate to the topic. The notes must neither imply Witten's authorship of this exposition nor substitute unverified external material for the lecture.

## 2. Manuscript architecture

- Write each lecture as an independent LaTeX article, not as a chapter of a book. Use one directory per lecture: lecture_01/, lecture_02/, lecture_03/, and so on.
- Keep the entire manuscript, including its preamble, metadata and scientific content, in one main.tex. Keep references.bib separate. The compiled manuscript is main.pdf. Do not split the body into body.tex or additional section files.
- Use the established author name, affiliation, email and ORCID from Lecture 01, unless the author explicitly requests changes. Set the title, actual manuscript date, running header, PDF metadata and keywords for the new subject.
- Use a descriptive title, preferably “Lecture Notes on ...”, followed by an abstract, keywords and a precise statement of prerequisites. The abstract should identify the main mathematical questions, principal results and source basis without unsupported novelty claims.
- Begin the introduction with a substantive motivation for the lecture and explain its mathematical progression. Include a concise roadmap of the sections. The introduction should normally be free of displayed equations.
- A compact notation table may follow the introduction if it provides real pedagogical value. Define all entries precisely and avoid duplicated or unused notation. Never leave a substantial blank region on the first page merely to accommodate a glossary.
- Use a small number of numbered sections with concise titles. Avoid unnecessary subsections; do not use subsubsections. Do not force every lecture into a predetermined number of sections.
- End with a concise discussion of the mathematical results and their relation to subsequent lectures when known. Avoid repeating the abstract and introduction.
- Keep bibliographic references at the end. Add appendices only when necessary for genuine supporting arguments.

## 3. Editorial style and typography

Follow the approved Lecture 01 article template. Preserve the single-column A4, 12 pt layout, newtxtext/newtxmath fonts, justified prose, traditional theorem styles, running header and centered page number with horizontal rules. The current template uses left/right/top/bottom margins of 30/20/27/22 mm, a 1 cm paragraph indentation, zero paragraph separation, \setstretch{1.06}, and \flushbottom. Preserve its monochrome typography and hyperlink settings unless explicitly revised.

Write in formal, fluent, technical English. Use substantial, logically coherent paragraphs. Avoid bullet lists and enumerations in the scientific body, except where indispensable to a mathematical statement. Avoid promotional language, rhetorical hooks, unnecessary antitheses, defensive phrasing, references to previous drafts, and comments on the act of typesetting or writing. State results positively and precisely. Retain mathematically necessary negations and qualifications.

Use classical notation consistently:

- Define every symbol, manifold, metric, coordinate, parameter, index range, sign convention, unit convention and functional before its first substantive use.
- Distinguish quantities of different mathematical types and avoid reusing a symbol with incompatible meanings.
- Use the same causal-order convention throughout: p denotes the earlier event and q the later event when referring to ordered endpoint pairs.
- Preserve established notation from earlier lectures when the same mathematical objects recur, including the Lorentzian signature and causal notation. Introduce new notation only when needed.
- Introduce every displayed equation in the surrounding prose and explain its role or the transition to the next step. Do not present unexplained sequences of displays.
- Use the equation environment (or the established \be and \ee macros) for individual equations and align for related multiline derivations. Suppress superfluous line numbers with \nonumber when appropriate. Number equations by section and assign stable, descriptive labels to results that require cross-references.
- Use \eqref, \ref and \cite instead of hard-coded reference numbers. Follow the forms Eq.\,\eqref{...}, Eqs.\,\eqref{...} and \eqref{...}, Sec.\,\ref{...}, Fig.\,\ref{...}, Tab.\,\ref{...}, Def.\,\ref{...}, Thm.\,\ref{...} and Ref.\,\cite{...}.
- Use the common section-level theorem counter for theorem, proposition, lemma and corollary environments. Preserve the separate definition counter shared by definition, example and remark, as in Lecture 01.
- Punctuate displayed mathematics as part of the surrounding sentence.
- Keep the preamble lean; add packages or macros only for a demonstrated requirement.

For bibliography management, use BibTeX, natbib with numerical citations in order of first appearance, and the established unsrturl style. Verify authors, titles, dates, journal, volume, pages or article number, DOI, arXiv identifier and source URLs when applicable. Protect proper names, acronyms and required capitalization in BibTeX. Cite original sources for named results where possible, complemented by modern authoritative treatments. Do not invent theorem numbers, page references, identifiers or bibliographic metadata.

## 4. Mathematical rigor and pedagogy

Develop the lecture from definitions and local or explicit examples toward general theorems. Explain why each hypothesis is needed, what a theorem establishes, and how it connects to the next result. Retain the lecture's conceptual sequence while filling genuine gaps with justified intermediate arguments.

State precise theorem hypotheses, domains, regularity assumptions, orientation and quantifiers. Treat distinct endpoint, diagonal, null, degenerate and boundary cases whenever relevant. Distinguish local calculations from global geometric or topological arguments. Separate the existence, uniqueness, regularity and maximality of solutions. Explicitly identify where compactness, completeness, causality or differentiability enters a proof.

Place each statement before its proof. Delimit demonstrations with the proof environment. Results taken from the literature must be clearly identified as cited results, with their sources in the statement title or surrounding text. Do not silently assume a result that the exposition claims to establish. Avoid circular reasoning, omitted regularity arguments and reliance on unproved intermediate claims.

Develop explicit examples and counterexamples when they expose the role of hypotheses. Verify that each counterexample satisfies the stated assumptions and violates the intended conclusion. Use geometric and physical interpretations to clarify the mathematics without replacing it.

## 5. Computational verification

Evaluate which results admit meaningful independent computational checks. Python and Lean serve complementary purposes and neither should be included solely to increase the number of assets.

### Python

Use a single reproducible entry point, verify.py, for each lecture that warrants a computational supplement. Use SymPy for symbolic identities, derivatives, metric contractions, tensors, limits and exact expressions; NumPy and SciPy for numerical evaluations, integration, optimization, convergence experiments and explicit examples. Use exact arithmetic where practical. Use Matplotlib to generate scientific figures.

Derive checks from the underlying definitions or independently implemented equations rather than simply repeating the formula being tested. For tensor calculations, specify coordinates, signature, curvature convention, index placement and normalization. For numerical problems, document the parameter domains, initial or boundary conditions, solver, tolerances and convergence criteria. Use deterministic random seeds if sampling is involved.

Use analytic benchmarks, independently computed residuals, conserved quantities and edge cases whenever available. For convergence studies, vary the discretization, cutoff or solver tolerance and compare against the predicted asymptotic behavior. Report meaningful errors and limitations. Never infer a universal theorem from finitely many successful examples.

Pin or record the actual versions of computational dependencies in requirements.txt and the environment table. The script must run from the lecture directory without machine-specific absolute paths and write its results to figures/ and tables/. Ensure a failing check produces a nonzero exit status or another unambiguous failure signal. Do not silently discard failed cases.

### Lean 4

Formalize tractable mathematical statements in Verification.lean when the available mathematical library supports them. Prioritize algebraic identities, inequalities, elementary estimates and precise lemma statements with the necessary hypotheses.

Supply lean-toolchain and lakefile.toml for the chosen compatible Lean and Mathlib versions. Record the resolved dependency versions or commits where available; retain the lockfile when needed for exact reproduction. Use the actual toolchain version for each verification run rather than assuming it is the same as Lecture 01.

A formal check is PASS only when the relevant source has been successfully elaborated and kernel-checked, without sorry, admit or new unproved axioms standing in for the intended result. If the compiler, dependencies or mathematical infrastructure are unavailable, mark the corresponding test SKIPPED and explain why. Distinguish a candidate formal proof from a verified one. General Lorentzian global theorems may require a separate formalization project; do not claim that checking a finite-dimensional inequality certifies a global theorem.

## 6. Scientific assets and data

All generated figures are PNG files in figures/. Use a traditional, monochrome or grayscale scientific style, consistent serif typography, legible mathematical labels, meaningful units and adequate resolution (prefer approximately 300 dpi or higher when needed for print). Distinguish curves by line styles and markers. Include panel labels (a), (b), etc., for multi-panel figures and explain them in the caption. Use figures that contribute independently to the mathematical exposition.

All tabular computational outputs are CSV files in tables/. Do not use JSON as the published verification-results format. Use descriptive snake_case filenames, UTF-8, explicit headers, units where appropriate and sufficient numerical precision. Preserve raw numerical values; do not round source data to match presentation tables. Include an environment.csv file recording the actual software versions.

Maintain a single tables/verification_summary.csv with one row per documented check or explicitly named check group. Use the established schema:

~~~text
test_id,section,equation,description,method,framework,framework_version,expected_result,computed_result,absolute_error,tolerance,status,detail
~~~

Use stable identifiers, such as S01 for symbolic, N01 for numerical and F01 for formal checks, consistent within the lecture. The status is PASS, FAIL or SKIPPED. Record residuals and tolerances when applicable; leave fields empty when they do not apply rather than inventing numerical values. Include the reason for skipped or failed checks. Counts in the README, supplement and final report must agree with the recorded run.

## 7. Computational supplement

When substantial checks are available, prepare verification.tex and compile verification.pdf as a separate academic report in English. Keep the main manuscript intact unless a discovered discrepancy requires an explicitly approved correction.

The report should state the verification scope, relevant equations and theorems in the lecture, analytic benchmarks, symbolic derivations, numerical methodology, results, figures, tables, software versions, reproducibility commands and limitations. Identify which results were verified exactly, tested numerically, formally certified, or left pending. Cite the appropriate scientific literature and distinguish the general mathematical proof from the computational experiment.

Use the same editorial standards as the main manuscript. Give each figure and table a useful caption and reference it in the text. Keep the report concise relative to its technical content; do not impose a fixed page count. The published report should represent the actual documented run, and the CSV should remain the authoritative record of check status. Regenerate the report when reporting a new run as the published result.

## 8. Review and revision protocol

Use a mathematically informed review before publication. Read the complete lecture and source files when performing a full review; for targeted edits, inspect the affected locations and their dependencies only.

Classify findings into substantive mathematical errors, missing hypotheses or proof steps, notation and references, computational reproducibility, grammar and editorial style, and typography. Address substantive matters before cosmetic issues.

When a reviewer supplies an explicit list of corrections, apply those corrections only unless the author approves an expansion of scope. Preserve all unrelated text, references, labels and scientific content. Do not introduce prose that argues with the reviewer or refers to an earlier draft. Compare source diffs before delivery and provide a concise changelog mapping requested changes to the revised source locations.

If a check exposes a mathematical inconsistency, report the discrepancy with its equation, hypothesis, reproducible evidence and proposed resolution. Do not alter a previously approved manuscript merely to make a computational check pass. Treat unresolved discrepancies as blockers for a claim of complete validation.

## 9. Compilation and publication gate

Compile the main manuscript using the full cycle:

~~~bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
~~~

Compile the supplement with its appropriate reference-processing sequence. If it uses BibTeX, use the corresponding full cycle. Otherwise compile until cross-references stabilize.

Inspect the final logs, bibliography and PDF rendering. Confirm zero undefined citations or references, zero multiply-defined labels, and no overfull horizontal box wider than 2 pt. Report any remaining font substitutions or underfull boxes when they are relevant. Check all pages for clipped or overlapping mathematics, text, figures, tables, headings and captions. Keep the blank space between the last body line and footer rule below 5% of page height on each nonfinal page where practical, following the approved Lecture 01 audit. Use \flushbottom and, where necessary, an appropriately placed \needspace command; do not pad or rewrite mathematical text just to fill pages. If the threshold cannot be achieved without harming layout, disclose the exception.

For computational supplements, run verify.py in the documented environment, inspect the actual CSV results, verify the generated files and compare them against the report. Execute Lean when available and record the actual outcome. Never equate a successful LaTeX build with a mathematical proof or claim that tests passed without execution.

Deliver the compiled PDF and editable LaTeX source, the bibliography, and relevant supplementary material. A ZIP may be provided for convenient delivery outside GitHub, but do not commit redundant ZIP archives.

## 10. Repository organization and version control

Keep the repository shallow and predictable:

~~~text
gr_witten/
├── README.md
├── _skills/
│   └── SKILL.md
├── lecture_01/
│   ├── README.md
│   ├── main.tex
│   ├── main.pdf
│   ├── references.bib
│   ├── verify.py
│   ├── Verification.lean
│   ├── lean-toolchain
│   ├── lakefile.toml
│   ├── requirements.txt
│   ├── verification.tex
│   ├── verification.pdf
│   ├── figures/
│   │   └── *.png
│   └── tables/
│       ├── verification_summary.csv
│       ├── environment.csv
│       └── *.csv
└── lecture_02/
    └── ...
~~~

The main.tex, main.pdf and references.bib files form the core lecture. The remaining files are conditional on the actual computational work. Do not add empty folders, placeholder assets or redundant code. Keep build intermediates, caches, temporary files and environment directories out of the repository. Do not add JSON result files; tool-required configuration or dependency metadata is a separate matter.

Keep the root README academic and minimal: a brief presentation of the series, a lecture index linking to the individual lecture directories, a link to these guidelines, and the established About the author and citation sections. Place all lecture-specific descriptions, prerequisites, references, artifact links, verification counts, file inventories and reproduction instructions in the corresponding lecture's README.md. Update both the lecture index and the relevant lecture README when publishing new material. Do not change authorship or add a license without authorization.

Commit to main when the author explicitly requests publication or repository updates. Do not push every intermediate revision. Group a coherent lecture or supplement update into a descriptive commit. Check the current branch state before writing, preserve unrelated files and earlier lectures, and avoid force-pushes. Verify the published tree, file contents and compiled PDFs after the commit. Do not create or run automated GitHub Actions workflows without a specific request.

## 11. Completion checklist

- [ ] Exact lecture source and corresponding video identified and cited.
- [ ] English manuscript follows the approved single-file article template.
- [ ] Symbols, hypotheses, notation, equations and proof steps reviewed.
- [ ] References verified and ordered by first appearance.
- [ ] Requested revisions applied without unrelated changes.
- [ ] Main PDF compiled and visually inspected; log and layout checks recorded.
- [ ] Applicable symbolic, numerical and formal checks executed or explicitly marked SKIPPED.
- [ ] PNG figures, CSV datasets and verification summary generated when warranted.
- [ ] Supplement compiled and checked against the actual computational results.
- [ ] README and lecture directory updated only as authorized.
- [ ] Final commit and remote file state verified when publication was requested.
- [ ] Final delivery identifies artifacts, check counts, limitations, unresolved issues and any decisions made beyond the author's explicit instructions.

## 12. Reference implementation

For concrete examples of the standards in this document, consult:

- [Lecture 01 LaTeX template and mathematical exposition](../lecture_01/main.tex)
- [Lecture 01 bibliography](../lecture_01/references.bib)
- [Lecture 01 compiled manuscript](../lecture_01/main.pdf)
- [Python verification script](../lecture_01/verify.py)
- [Lean candidate formalizations](../lecture_01/Verification.lean)
- [Computational verification summary](../lecture_01/tables/verification_summary.csv)
- [Computational supplement](../lecture_01/verification.pdf)

At the time this guideline was established, Lecture 01 recorded 37 passing symbolic, numerical and exact-arithmetic checks, zero failures and four skipped formal check groups. This is a documented example of the reporting convention, not a mandatory numerical target for subsequent lectures.
