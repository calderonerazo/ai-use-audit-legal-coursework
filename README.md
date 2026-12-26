# AI-Use Audit of Legal Coursework

**A defensible method to detect and grade AI use in law assignments: evidence ranked by strength, every citation checked against the statute, and Wilson confidence intervals instead of guesses.**

I designed and ran this audit on 30 papers of a Commercial Law course at a Salvadoran university (October 2026). This public version keeps the method and the aggregate results only: no names, student IDs, texts, or answer key.

*Auditoría de uso de IA en trabajos de Derecho. Resumen en español al final.*

## Why it matters for legal AI

The same skills that grade a student's AI-assisted answer grade a model's legal output: find the hallucinated or repealed citation, tell objective evidence from stylistic hunches, and state how sure you are. This project is a working evaluation method for legal text, tested on real documents.

## Method

1. **Evidence ranked by strength** ([taxonomy](metodologia/taxonomia_indicios.md)). The strongest proof is a *shared legal error* across papers, then *objective tool residue* (assistant notes, template brackets, garbled image-generator text, metadata), then *repealed or nonexistent citations*. Style alone never decides a case.
2. **Every citation verified** against the official text of the code in force, recording what each cited article actually regulates.
3. **Common-source groups**: papers sharing text or errors are clustered and graded by strength of evidence.
4. **Disclosure vs. evidence matrix**: disclosing AI use does not predict use; it changes the consequence (integrity issue, insufficient disclosure, or quality-only grading).
5. **Uncertainty stated**: Wilson 95 % intervals ([`wilson.py`](wilson.py), tested in [`test_wilson.py`](test_wilson.py)) project what to expect in a comparable group.
6. **Oral defense before any sanction**, with questions drawn from each paper's review form ([example](metodologia/ficha_revision.md)).

## Results (n = 30)

| Medida | Casos | Proporción | IC 95 % (Wilson) | Esperado por cada 10 |
| --- | --- | --- | --- | --- |
| Indicio medio o superior | 27 de 30 | 90 % | 74 % – 97 % | 7.4 a 9.7 |
| Indicio alto o medio-alto | 25 de 30 | 83 % | 66 % – 93 % | 6.6 a 9.3 |
| Indicio alto | 19 de 30 | 63 % | 46 % – 78 % | 4.6 a 7.8 |
| Restos objetivos de la herramienta | 15 de 30 | 50 % | 33 % – 67 % | 3.3 a 6.7 |
| En un grupo con fuente común | 14 de 30 | 47 % | 30 % – 64 % | 3.0 a 6.4 |
| Declaración de autoría no presentada | 10 de 30 | 33 % | 19 % – 51 % | 1.9 a 5.1 |
| Pregunta clave mal resuelta o sin concluir | 8 de 30 | 27 % | 14 % – 44 % | 1.4 a 4.4 |
| Citas de artículos derogados o inexistentes | 7 de 30 | 23 % | 12 % – 41 % | 1.2 a 4.1 |

Data: [`datos/agregados.csv`](datos/agregados.csv). Reproduce with `python wilson.py datos/agregados.csv`.

**Key findings**

- **Objective evidence carries the case.** Half the papers kept residue from the tool, which survives a challenge better than style analysis.
- **The AI failed where the assignment measured understanding.** 8 papers got the key question wrong or left it unresolved; 7 cited repealed or nonexistent articles.
- **Disclosure does not predict use.** High evidence appeared both among non-disclosers (8 of 10) and disclosers (9 of 17).
- **Nearly half worked from a common source**: 14 students in 5 groups.

## Limits

- Per paper, the review covered the cover page, one theory part, one case, the concept map and the disclosure (3–9 pages); one unreviewed page could hold evidence either way.
- The evidence level is a convergence of signals, not a percentage of generated text.
- Intervals assume the group is representative of others taking the same assignment under the same rules.
- This is not conclusive proof. Each verdict is a lead for the oral defense, where it is confirmed or dismissed.

## Recommendations that came out of it

Ask for prompt history, include a handwritten in-class part, and require each cited article with its page number in the code.

## Privacy

Student names, IDs, papers and the answer key are not published and never leave the instructor's files. The course and institution are described generically.

## Resumen en español

Diseñé y apliqué una metodología para auditar el uso de IA en 30 trabajos de Derecho Mercantil: evidencia ordenada por fuerza (error jurídico compartido, restos de la herramienta, citas derogadas), verificación de cada cita contra el texto vigente, grupos de fuente común e intervalos de confianza de Wilson. La misma lógica sirve para evaluar resultados de modelos de IA jurídica. Solo se publican la metodología y los agregados, sin datos de estudiantes.

---
Roberto Calderón · Abogado de la República de El Salvador
