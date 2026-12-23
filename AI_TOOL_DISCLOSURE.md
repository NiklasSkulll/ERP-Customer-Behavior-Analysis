<div align="center">

# AI Tool Use Disclosure

[![Claude Sonnet 4.6](https://img.shields.io/badge/Claude%20Sonnet%204.6-Anthropic%20model-%23352898?style=flat&labelColor=%23138343)](https://www.anthropic.com/news/claude-sonnet-4-6)
[![GPT-5.5 Pro](https://img.shields.io/badge/GPT--5.5%20Pro-OpenAI%20model-%23352898?style=flat&labelColor=%23138343)](https://developers.openai.com/api/docs/models/gpt-5.5-pro)
[![GPT-5.6 Sol](https://img.shields.io/badge/GPT--5.6%20Sol-OpenAI%20model-%23352898?style=flat&labelColor=%23138343)](https://developers.openai.com/api/docs/models/gpt-5.6-sol)
[![GPT-6 Astra](https://img.shields.io/badge/GPT--6%20Astra-OpenAI%20model-%23352898?style=flat&labelColor=%23138343)](https://developers.openai.com/api/docs/models/gpt-6-astra)
[![GPT-6 Sol](https://img.shields.io/badge/GPT--6%20Sol-OpenAI%20model-%23352898?style=flat&labelColor=%23138343)](https://developers.openai.com/api/docs/models/gpt-6-sol)
[![GPT-6.1 Sol](https://img.shields.io/badge/GPT--6.1%20Sol-OpenAI%20model-%23352898?style=flat&labelColor=%23138343)](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
[![Consensus in ChatGPT](https://img.shields.io/badge/Consensus-Research%20tool-%23352898?style=flat&labelColor=%23138343)](https://consensus.app/)

[![MCP Serena](https://img.shields.io/badge/Serena-MCP%20server-%231D9FD7?style=flat&labelColor=%2330363D)](https://github.com/oraios/serena/releases/tag/v2.0.0)
[![ARS-Codex](https://img.shields.io/badge/ARS--Codex-Codex%20plugin-%231D9FD7?style=flat&labelColor=%2330363D)](https://github.com/Imbad0202/academic-research-skills-codex/releases/tag/v3.24.5%2Bcodex.1)
[![Superpowers](https://img.shields.io/badge/Superpowers-Codex%20plugin-%231D9FD7?style=flat&labelColor=%2330363D)](https://github.com/obra/superpowers/releases/tag/v7.0.2)

</div>

## Table of Contents

- [Overview](#overview)
  - [Supporting tools used with Codex](#supporting-tools-used-with-codex)
- [AI use by project stage](#ai-use-by-project-stage)
- [Verification, data protection and responsibility](#verification-data-protection-and-responsibility)
- [Bibliography](#bibliography)

---

## Overview

This document discloses the AI tools used in preparing this bachelor's thesis project, carrying out its analysis and supporting the writing of the thesis. It identifies the tools and models, the tasks for which they were used, the material provided as context and the kinds of output they produced. The project follows the six-phase [FUUCCE framework](docs/framework/fuucce_framework.md). The recorded use covers project preparation, all six phases, repository cleanup and thesis writing support. For Phases 1–6, cleanup and thesis writing support, I used GPT-6.1 Sol via Codex (OpenAI, 2026d).

AI tools supported research, planning, documentation and programming. Their outputs were suggestions and working material. The selection of sources, methodological decisions, interpretation of findings and final project content remain my responsibility. This disclosure follows the German Research Foundation's recommendation to make the purpose and extent of generative AI use transparent (Deutsche Forschungsgemeinschaft, 2023).

### Supporting tools used with Codex

I used the following tools and skills only in conjunction with GPT-6.1 Sol via Codex (OpenAI, 2026d). They supported Codex in accessing project context, structuring tasks, checking documentation and revising text. Their use was intended to make this work more effective and efficient; no measured efficiency gain is claimed.

- **MCP Serena** supported targeted navigation and inspection of source code, including symbols and references, and access to project context through stored memories (Oraios AI, 2026).
- **Superpowers** supplied workflows for task clarification, planning, systematic debugging, testing, review and verification (Vincent, 2026).
- **ARS-Codex** supplied structured skills for academic research and writing assistance, including text revision and checks of terminology and citations (Wu, 2026).
- The repository-local **[docs-audit skill](.agents/skills/docs-audit/SKILL.md)** guided comparisons of technical documentation and methodological descriptions with the implementation. It supported the identification of outdated statements, contradictions and missing documentation. This project file is linked directly rather than attributed to an external publication.

These supporting tools were applied as appropriate to the task; their inclusion here does not imply that every tool was used in every phase. Their outputs remained subject to my review and did not constitute independent scientific validation.

---

## AI use by project stage

| **Project stage**                                             | **AI tool and model**                                                                         | **Purpose and context provided**                                                                                                              | **AI-assisted output**                                                                                                                                 |
| ------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Preparation:** Research topic and literature search         | Claude Sonnet 4.6 (Anthropic, 2026); GPT-5.5 Pro (OpenAI, 2026a); GPT-6 Astra (OpenAI, 2026c) | Research topic, planned contribution and questions about related scientific work and methodological foundations.                              | Suggestions for relevant literature, comparisons with related research and feedback on the research focus.                                             |
| **Preparation:** Bibliography and literature overview         | GPT-5.6 Sol (OpenAI, 2026b); Consensus in ChatGPT (Consensus, n.d.)                           | Publication details or PDFs of selected papers; questions about the relevance and accuracy of sources and references.                         | Draft BibTeX entries and structured paper summaries. Additional AI-assisted searches and checks of references.                                         |
| **Preparation:** Project plan, data description and framework | GPT-6 Astra (OpenAI, 2026c); GPT-6 Sol (OpenAI, 2026e)                                        | Drafts of the project plan, data description and methodological framework, together with the research question and project scope.             | Critical feedback, proposed revisions, text drafts and suggestions for aligning the six framework phases with the available data and the project plan. |
| **Preparation:** Repository and development workflow          | GPT-6 Astra (OpenAI, 2026c); GPT-6 Sol (OpenAI, 2026e); GPT-6.1 Sol via Codex (OpenAI, 2026d) | Repository structure, configuration files and questions about Git, uv, Git LFS, Serena and the setup workflow.                                | Suggestions and revisions for repository documentation, configuration, a pre-commit hook, a pull request template and the project backlog.             |
| **Preparation:** Setup scripts and guides                     | GPT-6 Astra (OpenAI, 2026c); GPT-6 Sol (OpenAI, 2026e); GPT-6.1 Sol via Codex (OpenAI, 2026d) | Existing scripts, draft code and requirements for CSV-to-Parquet conversion, documentation generation, notebook conversion and initial setup. | Drafts and revisions of Python and shell scripts, explanations of their code and supporting setup documentation.                                       |
| **Phase 1:** Data understanding                               | GPT-6.1 Sol via Codex (OpenAI, 2026d)                                                         | Phase 1 requirements, the project documentation and the structure of the example datasets.                                                    | Assistance with implementing and revising the Phase 1 notebook and documenting data quality and suitability. I executed the notebook and reviewed its analytical content and results against the example data. |
| **Phase 2:** Data preparation and profile validation         | GPT-6.1 Sol via Codex (OpenAI, 2026d)                            | Project specifications, Phase 1 example-data evidence, researcher decisions, public notebook outputs and reported errors.                      | Preparation notebook, synthetic tests, debugging, export review, snapshot support and documentation alignment. The researcher executed and accepted the reviewed example-data workflow. |
| **Phase 3:** Change detection and characterisation | GPT-6.1 Sol via Codex (OpenAI, 2026d) | Prepared monthly profiles, detection requirements, calculation rules, researcher decisions and example-data results. | Assistance with implementing and debugging change detection, linked feature evidence and the collection of cases for taxonomy development. I executed and reviewed the resulting workflow and outputs. |
| **Phase 4:** Taxonomy construction | GPT-6.1 Sol via Codex (OpenAI, 2026d) | Change candidates and their evidence, taxonomy requirements and researcher decisions about type definitions and criteria. | Assistance with implementing and documenting the codebook, development-case reviews and the handoff to Phase 5. I reviewed and confirmed the taxonomy and its documented limits. |
| **Phase 5:** Classification and explanation | GPT-6.1 Sol via Codex (OpenAI, 2026d) | The confirmed codebook, linked change evidence, assignment and description requirements, and researcher feedback. | Assistance with implementing automatic type assignment, condition traces, evidence-based descriptions, review records and the frozen evaluation handoff. I executed the workflow and reviewed the assignments and descriptions. |
| **Phase 6:** Evaluation and discussion | GPT-6.1 Sol via Codex (OpenAI, 2026d) | The frozen method, evaluation commitments, controlled scenarios, reserved example-data histories and researcher review decisions. | Assistance with implementing evaluation and sensitivity workflows, checking exported evidence and drafting summaries of findings and limitations. I executed and reviewed the evaluation and confirmed the conclusions within the documented evidence limits. |
| **Repository cleanup and release preparation** | GPT-6.1 Sol via Codex (OpenAI, 2026d) | Repository files, reported issues, documentation and terminology, and requirements for reproducibility and preservation of existing run evidence. | Suggestions and revisions for code cleanup, utility fixes, documentation consistency and release preparation, with supporting checks. I reviewed changes and verification results before accepting them. |
| **Bachelor's thesis writing support** | GPT-6.1 Sol via Codex (OpenAI, 2026d) | Draft passages, the research question, methodological descriptions, documented findings and terminology requirements. | Suggestions for structure, wording, terminology and consistency, and revisions of draft passages. I selected, checked and revised the adopted text and remain responsible for its scientific content and citations. |

The table summarises types of use rather than individual prompts or every iteration. A tool's presence in a row does not mean that it independently produced every document or file mentioned in that row.

---

## Verification, data protection and responsibility

I read AI-generated text and code before adopting it and requested detailed explanations of generated code to understand its operation. For the literature work, I searched for the publications independently, obtained available PDFs, generated AI-assisted summaries and reviewed the summaries alongside the papers. I also used Consensus for additional AI-assisted checks of references.

I ran the AI-assisted scripts and notebooks myself, inspected their outputs and analysed the resulting data and findings. I compared the results with the underlying data, the documented calculation rules and the intended analytical steps, and revised the code where necessary. I also read the generated code and requested detailed explanations to understand how it works.

AI tools were provided with example datasets, project documentation and analyses of the example data. The published datasets are ERP-faithful example data further transformed with setup/create_example_dataset.py. Findings are limited to these examples and the separately documented controlled evaluation scenarios.

I decide which suggestions to adopt, revise or reject. I remain responsible for source selection and citation accuracy, the correctness of incorporated code and text, the interpretation of analytical results and the final contents of this repository. AI tools are not authors of the project.

---

## Bibliography

See [docs/literature/bibliography.md](docs/literature/bibliography.md).
