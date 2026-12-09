# General Relativity — Lecture Notes

This repository contains academic lecture notes on general relativity and Lorentzian geometry developed from Edward Witten's lectures and written treatments of causal structure, together with standard references in mathematical relativity. The notes are independent scholarly expositions: they reorganize the lecture material, supply definitions and intermediate arguments, expand calculations, and place the results within the established literature.

The repository is organized by lecture. Each directory contains the LaTeX source, bibliography, and compiled PDF for one lecture.

## Lecture notes

### Lecture 01 — Causality, Compactness, and Global Hyperbolicity

[**lecture_01/**](lecture_01/) develops the passage from local Lorentzian causal cones to the global compactness properties used in causality theory. The lecture treats causal curves and causal diamonds, compactness mechanisms in Minkowski spacetime, strong causality and non-imprisonment, punctured Minkowski spacetime, the universal cover of anti-de Sitter spacetime, Cauchy hypersurfaces and domains of dependence, limit-curve arguments, Lorentzian time separation, and the Avez–Seifert theorem.

The presentation distinguishes results proved directly in the notes from results quoted from the literature. The flat-spacetime arguments are developed explicitly before the corresponding global Lorentzian statements are introduced.

## Repository structure

~~~text
gr_witten/
├── README.md
└── lecture_01/
    ├── main.tex
    ├── body.tex
    ├── references.bib
    └── lecture_notes_causality_compactness_global_hyperbolicity_v4.pdf
~~~

Additional lectures will be added as `lecture_02/`, `lecture_03/`, and so forth, preserving the same shallow structure.

## Academic basis

The principal written source for Lecture 01 is:

- Edward Witten, “Light Rays, Singularities, and All That,” *Reviews of Modern Physics* **92**, 045004 (2020). DOI: [10.1103/RevModPhys.92.045004](https://doi.org/10.1103/RevModPhys.92.045004).

The corresponding Princeton lecture provides the pedagogical sequence:

- Edward Witten, *Physics 539: Topics in High-Energy Physics*, Lecture 1 (2022): [YouTube lecture](https://www.youtube.com/watch?v=-vS_WIa0vYo&list=PLwWlDvl8lCT4ntvF7TKWMyBfxtVGWDuVQ&index=1).

The mathematical development also uses standard references including Hawking and Ellis, O'Neill, Wald, Beem–Ehrlich–Easley, and the modern causality literature of Minguzzi and Sánchez. Full bibliographic metadata is maintained in [`lecture_01/references.bib`](lecture_01/references.bib).

## Editorial principles

The notes are written as self-contained academic material. Definitions are stated before use; equations are accompanied by the intermediate reasoning required for their derivation; related calculations are grouped in aligned displays; global statements are separated from their local or flat-spacetime prototypes; and bibliographic references are given for results not proved in full. The exposition assumes familiarity with differential geometry, Riemannian geometry through Hopf–Rinow, and real analysis through Arzelà–Ascoli.

## About the author

**Dr. Osvaldo L. Santos-Pereira**

<a href="mailto:olsp@if.ufrj.br">✉</a> **E-mail:** [olsp@if.ufrj.br](mailto:olsp@if.ufrj.br)  
<a href="https://ozsp12.github.io/">🌐</a> **Academic website:** [https://ozsp12.github.io/](https://ozsp12.github.io/)  
<a href="http://lattes.cnpq.br/6730251976463283">🎓</a> **Lattes CV:** [http://lattes.cnpq.br/6730251976463283](http://lattes.cnpq.br/6730251976463283)  
<a href="https://orcid.org/0000-0003-2231-517X"><img src="https://cdn.simpleicons.org/orcid/A6CE39" height="22" alt="ORCID" align="absmiddle"></a> **ORCID:** [https://orcid.org/0000-0003-2231-517X](https://orcid.org/0000-0003-2231-517X)  
<a href="https://scholar.google.com/citations?user=HIZp0X8AAAAJ&amp;hl=en"><img src="https://cdn.simpleicons.org/googlescholar/4285F4" height="22" alt="Google Scholar" align="absmiddle"></a> **Google Scholar:** [https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en](https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en)  
<a href="https://www.researchgate.net/profile/Osvaldo-Santos-Pereira"><img src="https://cdn.simpleicons.org/researchgate/00CCBB" height="22" alt="ResearchGate" align="absmiddle"></a> **ResearchGate:** [https://www.researchgate.net/profile/Osvaldo-Santos-Pereira](https://www.researchgate.net/profile/Osvaldo-Santos-Pereira)  
<a href="https://github.com/ozsp12"><img src="https://cdn.simpleicons.org/github/888888" height="22" alt="GitHub" align="absmiddle"></a> **GitHub:** [https://github.com/ozsp12](https://github.com/ozsp12)  
<a href="https://br.linkedin.com/in/ozsp12">in</a> **LinkedIn:** [https://br.linkedin.com/in/ozsp12](https://br.linkedin.com/in/ozsp12)  
<a href="https://substack.com/@olsp1982"><img src="https://cdn.simpleicons.org/substack/FF6719" height="22" alt="Substack" align="absmiddle"></a> **Substack:** [https://substack.com/@olsp1982](https://substack.com/@olsp1982)  
<a href="https://medium.com/@ozsp12"><img src="https://cdn.simpleicons.org/medium/888888" height="22" alt="Medium" align="absmiddle"></a> **Medium:** [https://medium.com/@ozsp12](https://medium.com/@ozsp12)  
<a href="https://www.youtube.com/@ozlsp12"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Education):** [https://www.youtube.com/@ozlsp12](https://www.youtube.com/@ozlsp12)  
<a href="https://www.youtube.com/@olsp1982"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Research):** [https://www.youtube.com/@olsp1982](https://www.youtube.com/@olsp1982)  
<a href="https://x.com/ozsp12"><img src="https://cdn.simpleicons.org/x/888888" height="22" alt="X" align="absmiddle"></a> **X:** [https://x.com/ozsp12](https://x.com/ozsp12)

## Citation and academic use

When using mathematical results, cite the original sources listed in the lecture bibliography. When referring specifically to the organization, derivations, or pedagogical presentation of these notes, cite this repository together with the relevant lecture. No open-source license is presumed unless a `LICENSE` file is explicitly added.
