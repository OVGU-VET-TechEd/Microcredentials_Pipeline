<!--
author:   ⟨Name⟩
email:    ⟨mail⟩
version:  0.0.0-draft
language: en
narrator: US English Female
mode:     Presentation
comment:  A self-learning micro-credential for future teachers
-->

# U1 · Learning from Examples

    --{{0}}--
Learning from Examples. Unit 1 of 5.

**How AI Works: Concepts You Can See, Change and Teach** · Unit 1/5 · 6 h

How a machine turns labelled examples into a rule – and why only new examples tell you whether it works.

## Learning outcomes

    --{{0}}--
Learning outcomes.

- **U1.LO1** explain how a classifier derives a decision rule from labelled examples, using the k-nearest-neighbour model as an example
- **U1.LO2** distinguish accuracy on training examples from accuracy on new examples and recognise overfitting in a simulation
- **U1.LO3** design a short explanation of "learning from examples" for pupils that anticipates one typical misconception

## The assistant that learned from last year

    --{{0}}--
Nobody wrote rules for this tool – it was built from examples. How does that work, and how would we check it?

Your school tests a tool that sorts incoming short answers into "probably correct" and "check this". Nobody wrote rules for it. The provider says: *"It learned from 20 000 answers that teachers marked last year."*

Two questions are worth asking before anyone relies on it:

1. How can a program sort answers when nobody told it the rules?
2. How would you find out whether it sorts **this year's** answers well?

This unit answers both questions with a model you can change with your own hands.

## Learning from examples instead of writing rules

    --{{0}}--
There are two ways to make a computer sort things.

- **Rules:** a person writes the decision down.
- **Learning:** a person collects **labelled examples**; an algorithm fits a **model** to them.
- Learning = performance at a task improves with experience (Mitchell, 1997).
- Vocabulary: **features · label · decision boundary**


    --{{1}}--
A learned model's rule is not written by anyone – it is produced by fitting the model to labelled examples.

      {{1}}
> [!NOTE] Key message
> A learned model's rule is not written by anyone – it is produced by fitting the model to labelled examples.

## Teachable Machine: train a classifier in the browser

    --{{0}}--
Teachable Machine lets you collect examples for two or three classes and train an image classifier in the browser, without code . You experience the whole cycle: collect labelled examples → train → test with new input.

**Why this resource:**

Teachable Machine lets you collect examples for two or three classes and train an image classifier in the browser, without code (Carney et al., 2020). You experience the whole cycle: collect labelled examples → train → test with new input.

**[Open the website: Teachable Machine: train a classifier in the browser](https://teachablemachine.withgoogle.com)**

    --{{1}}--
Create an Image project with two classes of objects (e.g. "pen" and "eraser"; do not use faces of other people). Give each class 20–30 example pictures and train. Then test with objects you did not show during training: a different pen, a pen in another light, a pen held by someone else. Note in your notes: which new inputs were sorted correctly, which not – and what the training examples had in common that the failing test inputs lacked.

      {{1}}
****************************************

**Your task:**

Create an *Image project* with two classes of **objects** (e.g. "pen" and "eraser"; do not use faces of other people). Give each class 20–30 example pictures and train. Then test with objects you did **not** show during training: a different pen, a pen in another light, a pen held by someone else. Note in your notes: which new inputs were sorted correctly, which not – and what the training examples had in common that the failing test inputs lacked.

<small>If this does not load: If the site does not load or you have no camera: take 10 photos each of two objects with your phone, sort them into two folders, and write down which features (colour, shape, background) a program could use to tell them apart. Then decide which of 4 new photos would probably be sorted wrongly and why.</small>

****************************************

## Borders from examples: k nearest neighbours

    --{{0}}--
The model sorts a new point by looking at the k closest training examples and taking the majority label. Before you touch anything: what will the coloured border look like with k = 1 – smooth or ragged? What happens to it when you add one orange point deep inside the teal region?

**Predict:**

The model sorts a new point by looking at the *k* closest training examples and taking the majority label. Before you touch anything: what will the coloured border look like with k = 1 – smooth or ragged? What happens to it when you add one orange point deep inside the teal region?

    --{{1}}--
Keep k = 1 and click a few "wrong" points into the other colour's area (choose the class with the buttons). Watch the regions. Raise k to 5, 11, 21. Switch to two moons and raise the label noise to 0.2. Compare training accuracy and test accuracy for k = 1 and k = 9.

      {{1}}
****************************************

<iframe src="simulations/knn.html?data=clusters&noise=0&k=1" title="Learning from examples: k nearest neighbours" style="width:100%;height:600px;border:0;"></iframe>

**Observe:**

1. Keep k = 1 and click a few "wrong" points into the other colour's area (choose the class with the buttons). Watch the regions.
2. Raise k to 5, 11, 21.
3. Switch to *two moons* and raise the label noise to 0.2. Compare **training accuracy** and **test accuracy** for k = 1 and k = 9.

[Open in a new tab](simulations/knn.html?data=clusters&noise=0&k=1) · <small>If this does not load: Draw two groups of dots on paper. For a new point, find its k closest dots and let them vote. Repeat with k = 1 and k = 9 and compare the borders you get.</small>

****************************************

    --{{2}}--
Why does k = 1 always reach 100 % on the training examples – and why does that say little about new examples? Use the words labelled example, neighbour and decision boundary.

      {{2}}
****************************************

**Explain:**

Why does k = 1 always reach 100 % on the training examples – and why does that say little about new examples? Use the words *labelled example*, *neighbour* and *decision boundary*.

****************************************

## Training examples, test examples and generalisation

    --{{0}}--
A model is built to work on new cases.

- Train on the **training set** – judge on the **test set** (Hastie et al., 2009).
- **Generalisation** = performance on new examples.
- **Overfitting:** training ≫ test · **Underfitting:** both low.
- More (and cleaner) data → more flexibility before overfitting.


    --{{1}}--
Only examples the model has not seen tell you whether it works.

      {{1}}
> [!NOTE] Key message
> Only examples the model has not seen tell you whether it works.

## When a model memorises noise

    --{{0}}--
The model is a curve fitted to the filled training points. Its degree sets how flexible it is. Sketch on paper how the curve will look at degree 1, 3 and 12 – and predict for which degree the error on the hollow test points will be smallest.

**Predict:**

The model is a curve fitted to the filled training points. Its *degree* sets how flexible it is. Sketch on paper how the curve will look at degree 1, 3 and 12 – and predict for which degree the error on the hollow **test** points will be smallest.

    --{{1}}--
Move the degree from 0 to 12 and watch both the curve and the lower chart (training error teal, test error orange). Then raise the number of training examples to 60 and repeat. Switch on "show the true pattern" only at the end.

      {{1}}
****************************************

<iframe src="simulations/overfitting.html?degree=1&n=14" title="Overfitting: when a model memorises noise" style="width:100%;height:620px;border:0;"></iframe>

**Observe:**

Move the degree from 0 to 12 and watch both the curve and the lower chart (training error teal, test error orange). Then raise the number of training examples to 60 and repeat. Switch on "show the true pattern" only at the end.

[Open in a new tab](simulations/overfitting.html?degree=1&n=14) · <small>If this does not load: Plot 8 noisy points that roughly follow a wave. Draw one smooth curve and one curve that passes through every point. Then add 8 new points: which curve predicts them better?</small>

****************************************

    --{{2}}--
Describe the shape of the two error lines in the lower chart. Why does the training error keep falling while the test error rises again? Why does more data move the best degree?

      {{2}}
****************************************

**Explain:**

Describe the shape of the two error lines in the lower chart. Why does the training error keep falling while the test error rises again? Why does more data move the best degree?

****************************************

## Perfect on the training data means it works

    --{{0}}--
The tool reached 100 % accuracy on the training data, so it will sort this year's answers correctly.

> **Common belief:** The tool reached 100 % accuracy on the training data, so it will sort this year's answers correctly.

    --{{1}}--
Accuracy on training examples can be made perfect by memorising them (k = 1, degree 12). Only accuracy on held-out examples that resemble the real use case says how the tool will perform – and only if this year's answers resemble last year's. When you meet a claim like this in a product description, ask for the test accuracy, how the test data were chosen, and whether they resemble your learners. Confronting a belief with a case where it visibly fails is the starting point for changing it .

      {{1}}
****************************************

**More accurate:**

Accuracy on training examples can be made perfect by memorising them (k = 1, degree 12). Only accuracy on held-out examples that resemble the real use case says how the tool will perform – and only if this year's answers resemble last year's.

When you meet a claim like this in a product description, ask for the **test** accuracy, how the test data were chosen, and whether they resemble your learners. Confronting a belief with a case where it visibly fails is the starting point for changing it (Posner et al., 1982).



****************************************

## Reflection: Your own learning from examples

    --{{0}}--
Recall something you learned mainly from examples rather than rules (e.g. recognising a dialect, grading essays, a sport). Where did you "overfit" – and what new example showed you? What does this suggest for explaining machine learning to pupils?

> Recall something you learned mainly from examples rather than rules (e.g. recognising a dialect, grading essays, a sport). Where did you "overfit" – and what new example showed you? What does this suggest for explaining machine learning to pupils?

## In your classroom: Learning from examples with pupils

    --{{0}}--
Pupils often assume that a computer always follows rules a programmer wrote.

Pupils often assume that a computer always follows rules a programmer wrote. Long and Magerko list "recognising that computers learn from data" as a core AI-literacy competency (Long & Magerko, 2020).

A short sequence for grade 8–10 that you can adapt:

1. **Predict:** show the k-NN simulation with k = 1. Pupils predict how the border changes when one point is added.
2. **Observe:** add the point; then raise k.
3. **Explain:** pupils formulate in one sentence where the border comes from.
4. **Transfer:** "Why would a spam filter trained on English e-mails fail on German ones?"

This Predict–Observe–Explain pattern makes pupils commit to a prediction before they see the result, so that the observation can contradict them (White & Gunstone, 1992).

## Evidence task: Explain learning from examples – with evidence

    --{{0}}--
Evidence task. Explain learning from examples – with evidence.

Produce three parts:

**A. Two simulation settings (k-NN or curve fitting).** Document one setting that generalises well and one that overfits: settings, a screenshot, training and test accuracy (or error).

**B. Explanation (250–400 words) for pupils of grade 8–10:** how a program can sort new cases from labelled examples, and why the test on new examples is what counts.

**C. One misconception** pupils are likely to have, and the concrete counter-example you would use.

**Output:**

One PDF or Markdown file (max. 2 pages incl. screenshots) in your portfolio, file name `U1_<your name>`.

<small>Criteria: U1.K1, U1.K2, U1.K3</small>

## Summary

    --{{0}}--
A learned model's rule comes from labelled examples, not from a person writing rules.

- A learned model's rule comes from **labelled examples**, not from a person writing rules.
- In k-NN, every border is visibly produced by the training examples; k controls how much single examples count.
- **Training accuracy** can be perfect by memorising; **test accuracy** on new examples is what counts.
- Overfitting = training ≫ test. More and cleaner data push the limit.


    --{{1}}--
Learning from examples produces a rule – testing on new examples tells you whether the rule is any good.

      {{1}}
> [!IMPORTANT] Key message
> Learning from examples produces a rule – testing on new examples tells you whether the rule is any good.


## Sources

    --{{0}}--
Sources.

1. Mitchell, T. M. (1997). *Machine learning*. McGraw-Hill.
2. Russell, S., & Norvig, P. (2021). *Artificial intelligence: A modern approach* (4th ed.). Pearson.
3. Carney, M., Webster, B., Alvarado, I., Phillips, K., Howell, N., Griffith, J., Jongejan, J., Pitaru, A., & Chen, A. (2020). Teachable Machine: Approachable web-based tool for exploring machine learning classification. *CHI EA '20*, 1–8. <https://doi.org/10.1145/3334480.3382839>
4. Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The elements of statistical learning: Data mining, inference, and prediction* (2nd ed.). Springer. <https://doi.org/10.1007/978-0-387-84858-7>
5. Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep learning*. MIT Press. <https://www.deeplearningbook.org>
6. Posner, G. J., Strike, K. A., Hewson, P. W., & Gertzog, W. A. (1982). Accommodation of a scientific conception: Toward a theory of conceptual change. *Science Education, 66*(2), 211–227. <https://doi.org/10.1002/sce.3730660207>
7. Long, D., & Magerko, B. (2020). What is AI literacy? Competencies and design considerations. *Proceedings of CHI '20*, 1–16. <https://doi.org/10.1145/3313831.3376727>
8. White, R., & Gunstone, R. (1992). *Probing understanding*. Falmer Press.

<small>Draft · core content not yet released (no QA record) · 2026-11-30</small>
