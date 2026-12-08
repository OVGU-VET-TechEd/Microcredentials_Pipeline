<!--
author:   ⟨Name⟩
email:    ⟨mail⟩
version:  0.0.0-draft
language: en
narrator: US English Female
mode:     Presentation
comment:  A self-learning micro-credential for future teachers
-->

# U5 · AI in the Classroom: Bias, Reliability, Responsibility

    --{{0}}--
AI in the Classroom: Bias, Reliability, Responsibility. Unit 5 of 5.

**How AI Works: Concepts You Can See, Change and Teach** · Unit 5/5 · 6 h

Same model, different errors – and how to decide whether a tool belongs in your lesson.

## Learning outcomes

    --{{0}}--
Learning outcomes.

- **U5.LO1** explain how unbalanced, biased or mismeasured training data lead to unequal error rates across groups
- **U5.LO2** assess an AI tool for a lesson against data protection, bias and reliability, transparency, human oversight and pedagogical value
- **U5.LO3** justify a decision (use, adapt or reject) for a concrete teaching situation

## A tool recommends pupils for the advanced course

    --{{0}}--
A provider offers a tool that recommends pupils for an advanced maths course.

A provider offers a tool that recommends pupils for an advanced maths course. It was trained on test scores and on the course decisions of previous years. It is "objective", the advert says, "because it is based on data, not on opinions".

You now have the tools to look behind such a claim: the model learned from examples (U1), its parameters were fitted to those examples (U2), and it reproduces patterns in them (U3, U4). So what happens when the examples themselves are skewed?

## Where bias enters a model

    --{{0}}--
A model fitted to data reproduces the patterns in that data – including patterns that are unfair or simply wrong for some groups.

- Bias enters through **representation · measurement · labels · use** (Barocas et al., 2023).
- Typical result: **unequal error rates**, not just "less accurate".
- Face analysis audit: up to 34.7 % errors for darker-skinned women vs. < 1 % for lighter-skinned men (Buolamwini & Gebru, 2018).


    --{{1}}--
A model is only as fair as the data, labels and thresholds it is built from.

      {{1}}
> [!NOTE] Key message
> A model is only as fair as the data, labels and thresholds it is built from.

## Bias lab: same model, different errors

    --{{0}}--
True ability is distributed equally in both groups, but the test underestimates group B a little, and group B is rare in the training data. Will the model overlook qualified learners in both groups equally often?

**Predict:**

True ability is distributed equally in both groups, but the test underestimates group B a little, and group B is rare in the training data. Will the model overlook qualified learners in both groups equally often?

    --{{1}}--
Read the table: compare "qualified but not recommended" for A and B. Set the measurement shift to 0 – what changes? Set the shift back to 0.6 and raise the share of B in the training data to 0.5. Set shift 0 and raise "past decisions overlooked qualified B" to 0.4. Try "model may use group membership" and the threshold slider.

      {{1}}
****************************************

<iframe src="simulations/bias-lab.html?shareB=0.15&shift=0.6&labelbias=0" title="Bias lab: same model, different errors" style="width:100%;height:660px;border:0;"></iframe>

**Observe:**

1. Read the table: compare "qualified but not recommended" for A and B.
2. Set the measurement shift to 0 – what changes?
3. Set the shift back to 0.6 and raise the share of B in the training data to 0.5.
4. Set shift 0 and raise "past decisions overlooked qualified B" to 0.4.
5. Try "model may use group membership" and the threshold slider.

[Open in a new tab](simulations/bias-lab.html?shareB=0.15&shift=0.6&labelbias=0) · <small>If this does not load: Imagine a placement test that, for group B, measures 10 points too low. Write down 10 learners per group with their true level and their measured score, apply one cut-off score and count per group how many qualified learners are not recommended.</small>

****************************************

    --{{2}}--
For each of the three data problems (rare group, mismeasured group, biased past labels), explain how it changes the error rate of qualified learners in group B. Which change of the threshold helps one group and harms the other?

      {{2}}
****************************************

**Explain:**

For each of the three data problems (rare group, mismeasured group, biased past labels), explain how it changes the error rate of qualified learners in group B. Which change of the threshold helps one group and harms the other?

****************************************

## Gender Shades

    --{{0}}--
The project website of the Gender Shades audit presents the results per group of four combinations of skin type and gender, with a short video . It shows unequal error rates in deployed commercial products, not in a toy model.

**Why this resource:**

The project website of the Gender Shades audit presents the results per group of four combinations of skin type and gender, with a short video (Buolamwini & Gebru, 2018). It shows unequal error rates in deployed commercial products, not in a toy model.

**[Open the website: Gender Shades](http://gendershades.org)**

    --{{1}}--
Look at the results per group. Note the largest and the smallest error rate and the likely causes the authors name. Compare them with the three data problems from the bias lab: which ones apply here?

      {{1}}
****************************************

**Your task:**

Look at the results per group. Note the largest and the smallest error rate and the likely causes the authors name. Compare them with the three data problems from the bias lab: which ones apply here?

<small>If this does not load: Read the abstract and the results table of the paper (link in the sources) and answer the same questions.</small>

****************************************

## Reliability, data protection and the legal frame

    --{{0}}--
Before an AI tool is used with pupils, three further questions are as important as bias.

- **Reliability:** who notices errors?
- **Data protection (GDPR):** legal basis · data minimisation · no solely automated significant decisions (GDPR, 2016).
- **EU AI Act:** admission, grading, level placement, test monitoring = high-risk; emotion recognition in schools prohibited; AI literacy duty (EU AI Act, 2024).

## UNESCO guidance for generative AI in education

    --{{0}}--
UNESCO's guidance sets out steps for regulating generative AI in education and research and for its pedagogically appropriate use, including the protection of learners' data and a proposed minimum age for independent use .

**Why this resource:**

UNESCO's guidance sets out steps for regulating generative AI in education and research and for its pedagogically appropriate use, including the protection of learners' data and a proposed minimum age for independent use (Miao & Holmes, 2023).

**[Open the website: UNESCO guidance for generative AI in education](https://doi.org/10.54675/EWZM9535)**

    --{{1}}--
Read the executive summary and the section on regulating the use of generative AI in education. Note three recommendations that apply to a teacher's decision about a single tool, and add them to your assessment checklist.

      {{1}}
****************************************

**Your task:**

Read the executive summary and the section on regulating the use of generative AI in education. Note three recommendations that apply to a teacher's decision about a single tool, and add them to your assessment checklist.

<small>If this does not load: Search your school's or federal state's current guidance on AI tools and note three requirements it sets for teachers.</small>

****************************************

## Activity: Assess a tool with the checklist

    --{{0}}--
Choose one AI tool you might use in a lesson (a chatbot, a feedback tool, a translation or image tool).

Choose one AI tool you might use in a lesson (a chatbot, a feedback tool, a translation or image tool). Assess it with this grid, using the provider's own documentation and a short test:

| Dimension | Guiding question |
|---|---|
| Pedagogical value | Which learning goal does it serve better than the alternative without AI? |
| Data protection | Which personal data are processed, where, and are inputs used for training? Is there a legal basis? |
| Bias | For which pupils could outputs be systematically worse (language, dialect, disability, background)? |
| Reliability | How often are outputs wrong in your test, and who will notice? |
| Transparency | Is it clear to pupils that AI is involved and how outputs arise? |
| Human oversight and legal frame | Does a teacher check every consequential output? Is the use high-risk or prohibited under the AI Act? |


**Output:**

The completed grid – it is part A of your evidence task.

## Mathematics is neutral, so the model is neutral

    --{{0}}--
A model is objective because it is mathematics, not opinion.

> **Common belief:** A model is objective because it is mathematics, not opinion.

    --{{1}}--
The computation is fixed, but which data are collected, which past decisions serve as labels, which features are measured and where the threshold is set are human choices. The model reproduces their consequences consistently – including unfair ones .

      {{1}}
****************************************

**More accurate:**

The computation is fixed, but which data are collected, which past decisions serve as labels, which features are measured and where the threshold is set are human choices. The model reproduces their consequences consistently – including unfair ones (Barocas et al., 2023).



****************************************

## Reflection: Who carries the errors?

    --{{0}}--
Picture your future classes. Which pupils would be most likely to carry the errors of an AI tool you might use? What could you do in advance to find out?

> Picture your future classes. Which pupils would be most likely to carry the errors of an AI tool you might use? What could you do in advance to find out?

## In your classroom: Making the decision transparent to pupils

    --{{0}}--
If you decide to use a tool, the decision itself is teaching material.

If you decide to use a tool, the decision itself is teaching material. Tell pupils which tool, why, what it does with their inputs, and what you check. Pupils who see a teacher weigh benefits and risks learn the evaluation competence that AI-literacy frameworks describe (Long & Magerko, 2020).

## Evidence task: Decision memo: an AI tool for my lesson

    --{{0}}--
Evidence task. Decision memo: an AI tool for my lesson.

Write a decision memo for a concrete lesson (subject, grade, learning goal):

**A. Assessment grid** – the six dimensions from the checklist, with tool-specific evidence.

**B. Bias evidence** – one bias-lab setting (screenshot, error rates per group) that illustrates a risk relevant to your tool, with an explanation of the mechanism.

**C. Decision** – use, adapt or reject, justified from A and B, with conditions of use and how you will inform pupils.

**Output:**

One PDF or Markdown file (max. 2 pages) in your portfolio, file name `U5_<your name>`.

<small>Criteria: U5.K1, U5.K2, U5.K3</small>

## Summary

    --{{0}}--
Bias enters through representation, measurement, labels and use – and shows up as unequal error rates.

- Bias enters through representation, measurement, labels and use – and shows up as **unequal error rates**.
- Before classroom use, assess pedagogical value, data protection, bias, reliability, transparency and human oversight.
- Several educational uses are **high-risk** under the EU AI Act; emotion recognition in schools is prohibited.
- A justified, transparent decision is itself an AI-literacy lesson.


    --{{1}}--
Using AI in class is a pedagogical and ethical decision – the mechanism tells you where to look for the risks.

      {{1}}
> [!IMPORTANT] Key message
> Using AI in class is a pedagogical and ethical decision – the mechanism tells you where to look for the risks.


## Sources

    --{{0}}--
Sources.

1. Barocas, S., Hardt, M., & Narayanan, A. (2023). *Fairness and machine learning: Limitations and opportunities*. MIT Press. <https://fairmlbook.org>
2. Buolamwini, J., & Gebru, T. (2018). Gender shades: Intersectional accuracy disparities in commercial gender classification. *Proceedings of Machine Learning Research, 81*, 77–91. <https://proceedings.mlr.press/v81/buolamwini18a.html>
3. Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 (General Data Protection Regulation). *Official Journal of the European Union*, L 119, 1–88. <https://eur-lex.europa.eu/eli/reg/2016/679/oj>
4. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). *Official Journal of the European Union*, L, 12.7.2024. <https://eur-lex.europa.eu/eli/reg/2024/1689/oj>
5. Miao, F., & Holmes, W. (2023). *Guidance for generative AI in education and research*. UNESCO. <https://doi.org/10.54675/EWZM9535>
6. Long, D., & Magerko, B. (2020). What is AI literacy? Competencies and design considerations. *Proceedings of CHI '20*, 1–16. <https://doi.org/10.1145/3313831.3376727>

<small>Draft · core content not yet released (no QA record) · 2026-11-30</small>
