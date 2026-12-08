---
unit: U1
---

::: hook id=U1.h1 minutes=15 title="The assistant that learned from last year" outcomes=U1.LO1
Your school tests a tool that sorts incoming short answers into "probably correct" and "check this". Nobody wrote rules for it. The provider says: *"It learned from 20 000 answers that teachers marked last year."*

Two questions are worth asking before anyone relies on it:

1. How can a program sort answers when nobody told it the rules?
2. How would you find out whether it sorts **this year's** answers well?

This unit answers both questions with a model you can change with your own hands.

@say: Nobody wrote rules for this tool – it was built from examples. How does that work, and how would we check it?
:::

::: concept id=U1.c1 minutes=30 title="Learning from examples instead of writing rules" outcomes=U1.LO1 sources=mitchell1997,russell2021
There are two ways to make a computer sort things.

**Writing rules.** A person states the decision explicitly: *if the answer contains "photosynthesis" and "light", mark it correct.* The behaviour is exactly as good as the rules someone wrote.

**Learning from examples.** A person collects **labelled examples** – inputs together with the correct output (answer → "correct"/"check"). A learning algorithm then adjusts a **model** so that its outputs match the labels as well as possible. The rule is not written down by anyone; it is the result of fitting the model to the examples.

Mitchell's classic definition puts it this way: a program learns from experience E with respect to a task T and a performance measure P if its performance at T, measured by P, improves with experience E [@mitchell1997]. For the marking tool: T = sorting answers, E = last year's marked answers, P = share of correctly sorted answers.

Three words you will use throughout the course:

- **Features** – what the model can measure about an input (here: positions on a plane; in reality e.g. word counts, pixel values).
- **Label** – the correct output for a training example.
- **Decision boundary** – the border between regions where the model gives different outputs [@russell2021].

@slide: - **Rules:** a person writes the decision down.
- **Learning:** a person collects **labelled examples**; an algorithm fits a **model** to them.
- Learning = performance at a task improves with experience [@mitchell1997].
- Vocabulary: **features · label · decision boundary**

@key: A learned model's rule is not written by anyone – it is produced by fitting the model to labelled examples.
:::

::: resource id=U1.r1 minutes=40 title="Teachable Machine: train a classifier in the browser" url=https://teachablemachine.withgoogle.com accessed=2026-11-30 outcomes=U1.LO1 sources=carney2020
@purpose: Teachable Machine lets you collect examples for two or three classes and train an image classifier in the browser, without code [@carney2020]. You experience the whole cycle: collect labelled examples → train → test with new input.
@task: Create an *Image project* with two classes of **objects** (e.g. "pen" and "eraser"; do not use faces of other people). Give each class 20–30 example pictures and train. Then test with objects you did **not** show during training: a different pen, a pen in another light, a pen held by someone else. Note in your notes: which new inputs were sorted correctly, which not – and what the training examples had in common that the failing test inputs lacked.
@fallback: If the site does not load or you have no camera: take 10 photos each of two objects with your phone, sort them into two folders, and write down which features (colour, shape, background) a program could use to tell them apart. Then decide which of 4 new photos would probably be sorted wrongly and why.
:::

::: simulation id=U1.s1 minutes=60 title="Borders from examples: k nearest neighbours" sim=knn preset="data=clusters&noise=0&k=1" outcomes=U1.LO1,U1.LO2 sources=hastie2009
@predict: The model sorts a new point by looking at the *k* closest training examples and taking the majority label. Before you touch anything: what will the coloured border look like with k = 1 – smooth or ragged? What happens to it when you add one orange point deep inside the teal region?
@observe:
1. Keep k = 1 and click a few "wrong" points into the other colour's area (choose the class with the buttons). Watch the regions.
2. Raise k to 5, 11, 21.
3. Switch to *two moons* and raise the label noise to 0.2. Compare **training accuracy** and **test accuracy** for k = 1 and k = 9.
@explain: Why does k = 1 always reach 100 % on the training examples – and why does that say little about new examples? Use the words *labelled example*, *neighbour* and *decision boundary*.
@params: The k-nearest-neighbour model is one of the simplest learning methods; it is used here because its rule is visible: every border comes directly from the training examples [@hastie2009, ch. 2.3].
@fallback: Draw two groups of dots on paper. For a new point, find its k closest dots and let them vote. Repeat with k = 1 and k = 9 and compare the borders you get.
:::

::: concept id=U1.c2 minutes=25 title="Training examples, test examples and generalisation" outcomes=U1.LO2 sources=hastie2009,goodfellow2016
A model is built to work on **new** cases. Its accuracy on the examples it was trained on is therefore a poor guide: a model can reproduce its training examples perfectly and still fail on everything else.

The standard procedure is to **hold back** part of the labelled data. The model is trained on the **training set** only; its quality is then measured on the **test set**, which it has never seen [@hastie2009]. The ability to perform well on new examples is called **generalisation** [@goodfellow2016, ch. 5.2].

Two failure patterns:

- **Overfitting** – the model follows details and noise of the training examples. Training accuracy is high, test accuracy clearly lower.
- **Underfitting** – the model is too rigid to capture the pattern. Both accuracies are low.

Between them is a sweet spot that depends on the amount and quality of data: more examples and less noise allow more flexible models before they overfit.

@slide: - Train on the **training set** – judge on the **test set** [@hastie2009].
- **Generalisation** = performance on new examples.
- **Overfitting:** training ≫ test · **Underfitting:** both low.
- More (and cleaner) data → more flexibility before overfitting.

@key: Only examples the model has not seen tell you whether it works.
:::

::: simulation id=U1.s2 minutes=60 title="When a model memorises noise" sim=overfitting preset="degree=1&n=14" outcomes=U1.LO2 sources=goodfellow2016
@predict: The model is a curve fitted to the filled training points. Its *degree* sets how flexible it is. Sketch on paper how the curve will look at degree 1, 3 and 12 – and predict for which degree the error on the hollow **test** points will be smallest.
@observe: Move the degree from 0 to 12 and watch both the curve and the lower chart (training error teal, test error orange). Then raise the number of training examples to 60 and repeat. Switch on "show the true pattern" only at the end.
@explain: Describe the shape of the two error lines in the lower chart. Why does the training error keep falling while the test error rises again? Why does more data move the best degree?
@fallback: Plot 8 noisy points that roughly follow a wave. Draw one smooth curve and one curve that passes through every point. Then add 8 new points: which curve predicts them better?
:::

::: misconception id=U1.m1 minutes=15 title="Perfect on the training data means it works" outcomes=U1.LO2 sources=posner1982
@myth: The tool reached 100 % accuracy on the training data, so it will sort this year's answers correctly.
@fact: Accuracy on training examples can be made perfect by memorising them (k = 1, degree 12). Only accuracy on held-out examples that resemble the real use case says how the tool will perform – and only if this year's answers resemble last year's.

When you meet a claim like this in a product description, ask for the **test** accuracy, how the test data were chosen, and whether they resemble your learners. Confronting a belief with a case where it visibly fails is the starting point for changing it [@posner1982].
:::

::: reflection id=U1.f1 minutes=15 title="Your own learning from examples" outcomes=U1.LO2,U1.LO3
@prompt: Recall something you learned mainly from examples rather than rules (e.g. recognising a dialect, grading essays, a sport). Where did you "overfit" – and what new example showed you? What does this suggest for explaining machine learning to pupils?
:::

::: transfer id=U1.t1 minutes=25 title="Learning from examples with pupils" outcomes=U1.LO3 sources=long2020,white1992
Pupils often assume that a computer always follows rules a programmer wrote. Long and Magerko list "recognising that computers learn from data" as a core AI-literacy competency [@long2020].

A short sequence for grade 8–10 that you can adapt:

1. **Predict:** show the k-NN simulation with k = 1. Pupils predict how the border changes when one point is added.
2. **Observe:** add the point; then raise k.
3. **Explain:** pupils formulate in one sentence where the border comes from.
4. **Transfer:** "Why would a spam filter trained on English e-mails fail on German ones?"

This Predict–Observe–Explain pattern makes pupils commit to a prediction before they see the result, so that the observation can contradict them [@white1992].
:::

::: evidence id=U1.e1 minutes=65 title="Explain learning from examples – with evidence" criteria=U1.K1,U1.K2,U1.K3
@task: Produce three parts:

**A. Two simulation settings (k-NN or curve fitting).** Document one setting that generalises well and one that overfits: settings, a screenshot, training and test accuracy (or error).

**B. Explanation (250–400 words) for pupils of grade 8–10:** how a program can sort new cases from labelled examples, and why the test on new examples is what counts.

**C. One misconception** pupils are likely to have, and the concrete counter-example you would use.
@output: One PDF or Markdown file (max. 2 pages incl. screenshots) in your portfolio, file name `U1_<your name>`.
:::

::: summary id=U1.z1 minutes=10 title="Summary" outcomes=U1.LO1,U1.LO2
- A learned model's rule comes from **labelled examples**, not from a person writing rules.
- In k-NN, every border is visibly produced by the training examples; k controls how much single examples count.
- **Training accuracy** can be perfect by memorising; **test accuracy** on new examples is what counts.
- Overfitting = training ≫ test. More and cleaner data push the limit.

@key: Learning from examples produces a rule – testing on new examples tells you whether the rule is any good.
:::
