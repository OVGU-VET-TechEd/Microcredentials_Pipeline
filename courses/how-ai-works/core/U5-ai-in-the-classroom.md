---
unit: U5
---

::: hook id=U5.h1 minutes=15 title="A tool recommends pupils for the advanced course" outcomes=U5.LO1
A provider offers a tool that recommends pupils for an advanced maths course. It was trained on test scores and on the course decisions of previous years. It is "objective", the advert says, "because it is based on data, not on opinions".

You now have the tools to look behind such a claim: the model learned from examples (U1), its parameters were fitted to those examples (U2), and it reproduces patterns in them (U3, U4). So what happens when the examples themselves are skewed?
:::

::: concept id=U5.c1 minutes=30 title="Where bias enters a model" outcomes=U5.LO1 sources=barocas2023,buolamwini2018
A model fitted to data reproduces the patterns in that data – including patterns that are unfair or simply wrong for some groups. Bias can enter at several points [@barocas2023]:

- **Representation:** a group is rare in the training data, so the fitted parameters mainly reflect the other groups.
- **Measurement:** the features measure the same ability differently for different groups (e.g. a test in a language that some pupils speak less well).
- **Labels:** past decisions used as "correct" labels were themselves unequal.
- **Use:** a model is applied to people unlike those it was trained on, or its threshold is set without looking at who bears the errors.

The result is often not a lower accuracy overall but **unequal error rates** between groups. A well-known audit of commercial face-analysis systems found error rates of up to 34.7 % for darker-skinned women and below 1 % for lighter-skinned men [@buolamwini2018].

@slide: - Bias enters through **representation · measurement · labels · use** [@barocas2023].
- Typical result: **unequal error rates**, not just "less accurate".
- Face analysis audit: up to 34.7 % errors for darker-skinned women vs. < 1 % for lighter-skinned men [@buolamwini2018].

@key: A model is only as fair as the data, labels and thresholds it is built from.
:::

::: simulation id=U5.s1 minutes=70 title="Bias lab: same model, different errors" sim=bias-lab preset="shareB=0.15&shift=0.6&labelbias=0" outcomes=U5.LO1 sources=barocas2023
@predict: True ability is distributed equally in both groups, but the test underestimates group B a little, and group B is rare in the training data. Will the model overlook qualified learners in both groups equally often?
@observe:
1. Read the table: compare "qualified but not recommended" for A and B.
2. Set the measurement shift to 0 – what changes?
3. Set the shift back to 0.6 and raise the share of B in the training data to 0.5.
4. Set shift 0 and raise "past decisions overlooked qualified B" to 0.4.
5. Try "model may use group membership" and the threshold slider.
@explain: For each of the three data problems (rare group, mismeasured group, biased past labels), explain how it changes the error rate of qualified learners in group B. Which change of the threshold helps one group and harms the other?
@params: In real systems, different fairness measures (equal selection rates, equal error rates) can generally not all be satisfied at once; choosing between them is a value decision, not a technical one [@barocas2023].
@fallback: Imagine a placement test that, for group B, measures 10 points too low. Write down 10 learners per group with their true level and their measured score, apply one cut-off score and count per group how many qualified learners are not recommended.
:::

::: resource id=U5.r1 minutes=30 title="Gender Shades" url=http://gendershades.org accessed=2026-11-30 outcomes=U5.LO1 sources=buolamwini2018
@purpose: The project website of the Gender Shades audit presents the results per group of four combinations of skin type and gender, with a short video [@buolamwini2018]. It shows unequal error rates in deployed commercial products, not in a toy model.
@task: Look at the results per group. Note the largest and the smallest error rate and the likely causes the authors name. Compare them with the three data problems from the bias lab: which ones apply here?
@fallback: Read the abstract and the results table of the paper (link in the sources) and answer the same questions.
:::

::: concept id=U5.c2 minutes=30 title="Reliability, data protection and the legal frame" outcomes=U5.LO2 sources=euaiact2024,gdpr2016
Before an AI tool is used with pupils, three further questions are as important as bias.

**Reliability.** How often is the output wrong, and does anyone notice? Generative tools produce fluent errors (U4). A tool is only suitable where errors are checked by a person or are harmless.

**Data protection.** The General Data Protection Regulation applies to every tool that processes personal data of pupils: there must be a legal basis, data must be limited to what is necessary (*data minimisation*), and people have the right not to be subject to decisions based solely on automated processing that significantly affect them [@gdpr2016, Art. 5, Art. 22]. Many free tools use inputs for further training – unsuitable for pupil data.

**Legal frame for AI.** The EU AI Act treats several uses in education as **high-risk**, among them AI systems that decide on admission, evaluate learning outcomes, assess the appropriate level of education or monitor pupils during tests [@euaiact2024, Annex III]. Emotion recognition in educational institutions is prohibited except for medical or safety reasons [@euaiact2024, Art. 5]. Institutions that use AI must ensure sufficient AI literacy of their staff [@euaiact2024, Art. 4]. The obligations apply in stages; check the current state for your school.

@slide: - **Reliability:** who notices errors?
- **Data protection (GDPR):** legal basis · data minimisation · no solely automated significant decisions [@gdpr2016].
- **EU AI Act:** admission, grading, level placement, test monitoring = high-risk; emotion recognition in schools prohibited; AI literacy duty [@euaiact2024].
:::

::: resource id=U5.r2 minutes=25 title="UNESCO guidance for generative AI in education" url=https://doi.org/10.54675/EWZM9535 accessed=2026-11-30 outcomes=U5.LO2 sources=unesco2023
@purpose: UNESCO's guidance sets out steps for regulating generative AI in education and research and for its pedagogically appropriate use, including the protection of learners' data and a proposed minimum age for independent use [@unesco2023].
@task: Read the executive summary and the section on regulating the use of generative AI in education. Note three recommendations that apply to a teacher's decision about a single tool, and add them to your assessment checklist.
@fallback: Search your school's or federal state's current guidance on AI tools and note three requirements it sets for teachers.
:::

::: activity id=U5.a1 minutes=40 title="Assess a tool with the checklist" outcomes=U5.LO2,U5.LO3
Choose one AI tool you might use in a lesson (a chatbot, a feedback tool, a translation or image tool). Assess it with this grid, using the provider's own documentation and a short test:

| Dimension | Guiding question |
|---|---|
| Pedagogical value | Which learning goal does it serve better than the alternative without AI? |
| Data protection | Which personal data are processed, where, and are inputs used for training? Is there a legal basis? |
| Bias | For which pupils could outputs be systematically worse (language, dialect, disability, background)? |
| Reliability | How often are outputs wrong in your test, and who will notice? |
| Transparency | Is it clear to pupils that AI is involved and how outputs arise? |
| Human oversight and legal frame | Does a teacher check every consequential output? Is the use high-risk or prohibited under the AI Act? |
@output: The completed grid – it is part A of your evidence task.
:::

::: misconception id=U5.m1 minutes=15 title="Mathematics is neutral, so the model is neutral" outcomes=U5.LO1 sources=barocas2023
@myth: A model is objective because it is mathematics, not opinion.
@fact: The computation is fixed, but which data are collected, which past decisions serve as labels, which features are measured and where the threshold is set are human choices. The model reproduces their consequences consistently – including unfair ones [@barocas2023].
:::

::: reflection id=U5.f1 minutes=15 title="Who carries the errors?" outcomes=U5.LO3
@prompt: Picture your future classes. Which pupils would be most likely to carry the errors of an AI tool you might use? What could you do in advance to find out?
:::

::: transfer id=U5.t1 minutes=15 title="Making the decision transparent to pupils" outcomes=U5.LO3 sources=long2020
If you decide to use a tool, the decision itself is teaching material. Tell pupils which tool, why, what it does with their inputs, and what you check. Pupils who see a teacher weigh benefits and risks learn the evaluation competence that AI-literacy frameworks describe [@long2020].
:::

::: evidence id=U5.e1 minutes=65 title="Decision memo: an AI tool for my lesson" criteria=U5.K1,U5.K2,U5.K3
@task: Write a decision memo for a concrete lesson (subject, grade, learning goal):

**A. Assessment grid** – the six dimensions from the checklist, with tool-specific evidence.

**B. Bias evidence** – one bias-lab setting (screenshot, error rates per group) that illustrates a risk relevant to your tool, with an explanation of the mechanism.

**C. Decision** – use, adapt or reject, justified from A and B, with conditions of use and how you will inform pupils.
@output: One PDF or Markdown file (max. 2 pages) in your portfolio, file name `U5_<your name>`.
:::

::: summary id=U5.z1 minutes=10 title="Summary" outcomes=U5.LO1,U5.LO2,U5.LO3
- Bias enters through representation, measurement, labels and use – and shows up as **unequal error rates**.
- Before classroom use, assess pedagogical value, data protection, bias, reliability, transparency and human oversight.
- Several educational uses are **high-risk** under the EU AI Act; emotion recognition in schools is prohibited.
- A justified, transparent decision is itself an AI-literacy lesson.

@key: Using AI in class is a pedagogical and ethical decision – the mechanism tells you where to look for the risks.
:::
