# Content sources and verification

How the hand-written General Information questions are produced and what has and has not been checked. Read this before trusting a question for the exam.

## General Information, D1 (1987 Constitution): `curated_questions_d.json`
- **Where they come from.** Written by the assistant in `scripts/content/d1_*.py`, one line per question: leaf, difficulty, stem, correct answer, three wrong answers, and a reference such as `Art. VI, Sec. 27(1)`. `scripts/build_curated_d.py` turns them into `backend/app/resources/seed/curated_questions_d.json` (the app reads only the JSON). Run the builder again after editing a source file.
- **What the builder checks.** The leaf exists, four distinct options, a reference is present, no duplicate stem. It cannot check facts.
- **How the facts were checked (2026-12-25).** Each fact was written from the assistant's knowledge of the 1987 Constitution and compared with the text of Articles I to XVIII on constituteproject.org, read through a summarising tool (not a verbatim copy). Questions where the two disagreed were dropped or rewritten. Statements about interpretation rules (verba legis, self-executing provisions, and similar) rest on settled doctrine, not on constitutional text; their reference says so.
- **What has NOT been done.** No human has reviewed the questions. The source text was not compared character by character. Amendments and court decisions after 1987 were not checked against the questions (the Constitution itself has not been amended, but case law interprets it). Treat the reference on each question as the place to check it.
- **Licence.** The text of the Constitution is a public document of the Philippine government. The questions and explanations are original work.

## Status of the General Information leaves
- D1: 66 leaves (Fundamental principles, Legislative, Executive, Judicial, Constitutional Commissions, all 16 Bill of Rights leaves, and Articles IV to XVIII) now hold 10 or more stored questions at all three difficulties.
- Still at 3 stored questions: the D1 Government structure leaves, and all of D2, D3 and D4.
- Articles IV to XVIII: section numbers are cited where I was confident of the subsection. Where I was not, the reference names the section or the Article only. A fetched summary gave 18 months for sequestration orders; my reading of Art. XVIII, Sec. 26 says six months to file the action, so no question uses either figure.
- Some Bill of Rights questions rest on jurisprudence or statute rather than constitutional text (prior restraint, clear and present danger, warrantless-search exceptions, the scope of double jeopardy, BP 880). Their reference starts with "Doctrine". These are the ones most worth a human check.
