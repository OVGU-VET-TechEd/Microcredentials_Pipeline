---
unit: U2
---

::: hook id=U2.h1 minutes=15 title="What happens when a model is 'trained'?" outcomes=U2.LO1
News reports say a model "was trained for weeks on thousands of computers". It sounds like schooling. In fact, training is a precisely defined computation: a long series of small numerical adjustments, each one chosen to make a single number – the **loss** – a little smaller.

In this unit you will do these adjustments yourself, then let the computer take over, and find out why the size of each step matters so much.
:::

::: concept id=U2.c1 minutes=30 title="Parameters and loss" outcomes=U2.LO1 sources=goodfellow2016,hastie2009
Every model has **parameters**: numbers that determine its output. The simplest example is a straight line

*y = w · x + b*

with two parameters: the slope *w* and the intercept *b*. Different values of *w* and *b* give different lines – different models.

To say which line is "best" for some data, we need a number that measures how wrong a line is: the **loss** (also: error or cost function). A common choice is the **mean squared error**: for every data point take the vertical distance between point and line, square it, and average over all points [@hastie2009, ch. 3.2].

Training then means: **find the parameter values with the lowest loss**. For a line you could almost guess them. Large models have millions or billions of parameters, so they need a systematic procedure [@goodfellow2016, ch. 4.3].

You can picture all possible parameter combinations as a landscape: every point (*w*, *b*) has a height – its loss. The best model sits at the bottom of the deepest valley.

@slide: - **Parameters** = the numbers inside a model (line: *w*, *b*).
- **Loss** = one number for "how wrong": mean squared error [@hastie2009].
- **Training** = search for the parameters with the lowest loss.
- Picture: a **loss landscape** – we look for the lowest valley.

@key: Training does not store facts; it changes parameter values so that the loss gets smaller.
:::

::: simulation id=U2.s1 minutes=65 title="Fit a line – by hand, then by gradient descent" sim=line-fit preset="w=-1&b=2" outcomes=U2.LO1,U2.LO3 sources=goodfellow2016
@predict: Look at the points and the current line. In which direction would you move the slope *w* and the intercept *b*? Where on the right-hand loss landscape do you expect the best line to lie?
@observe:
1. Move *w* and *b* by hand until the loss is as small as you can get it. Note the loss.
2. Press **reset**, then **1 training step** five times and watch the orange dot on the landscape.
3. Press **run 40 steps**.
4. Switch on **add one extreme outlier** and repeat from the start. Where does the line end up now?
@explain: Why does every automatic step lower the loss? Why does a single outlier pull the line so strongly? (Hint: what happens to a distance when it is squared?)
@params: The automatic step is gradient descent: each parameter moves a little against the slope of the loss landscape at the current point [@goodfellow2016, ch. 4.3].
@fallback: Draw 6 points that roughly lie on a line. Lay a ruler on them in three positions and add up the squared vertical distances each time. The position with the smallest sum is the best fit.
:::

::: concept id=U2.c2 minutes=25 title="Gradient descent: small steps downhill" outcomes=U2.LO2 sources=goodfellow2016,rumelhart1986
Imagine standing on the loss landscape in fog. You cannot see the valley, but you can feel the slope under your feet. Gradient descent does exactly this:

1. compute the slope (the **gradient**) of the loss at the current parameters,
2. move every parameter a small step **against** the slope,
3. repeat.

As a formula for one parameter: *new value = old value − learning rate × slope*.

The **learning rate** sets the step size. Too small: progress is slow. Suitable: the loss falls steadily. Too large: the steps overshoot the valley, the parameters jump back and forth or even run away (**divergence**) [@goodfellow2016, ch. 4.3].

Two further effects matter in practice. A landscape can have several valleys; gradient descent stops in the one it reaches first (**local minimum**). **Momentum** carries part of the previous step forward, which can roll the parameters through small dips [@goodfellow2016, ch. 8.3]. For neural networks, the gradient of millions of parameters is computed efficiently with **backpropagation** [@rumelhart1986].

@slide: - Gradient descent: slope → step against it → repeat.
- *new = old − learning rate × slope*
- Learning rate: too small = slow · suitable = steady · too large = overshoot / diverge.
- Local minima · momentum · backpropagation for large networks [@rumelhart1986].
:::

::: simulation id=U2.s2 minutes=55 title="The learning rate experiment" sim=gradient-descent preset="lr=0.1&start=3" outcomes=U2.LO2 sources=goodfellow2016
@predict: The curve has two valleys. The start is at 3. With learning rate 0.1, where will the parameter end up after 20 steps? And with learning rate 1.0?
@observe: Run the experiment with learning rates 0.02, 0.1, 0.5 and 1.2 (press **animate** each time). Then start at −3.5. Finally, set the start back to 3, learning rate 0.1 and raise the momentum to 0.9.
@explain: Fill in a table: learning rate · what happened · final loss. Explain the three typical behaviours (slow, converging, overshooting). Why does momentum change which valley the parameter reaches?
@fallback: Draw a curve with two valleys. Put a coin on one side and move it a fixed fraction of the slope downhill, again and again. Try small and large fractions.
:::

::: resource id=U2.r1 minutes=25 title="Why momentum really works (Distill)" url=https://distill.pub/2017/momentum/ accessed=2026-11-30 outcomes=U2.LO2 sources=goh2017
@purpose: An interactive article with sliders for step size and momentum on a real optimisation problem [@goh2017]. It shows the same behaviours as your experiment in a richer setting. The mathematics is optional – the first interactive figure is enough.
@task: Use only the first interactive figure. Find one step size where the path converges smoothly and one where it oscillates. Then raise the momentum. Note which of your observations from the learning-rate experiment you can see again.
@fallback: Re-run the learning-rate experiment with momentum 0, 0.5 and 0.9 at learning rate 0.05 and compare the number of steps needed to settle.
:::

::: misconception id=U2.m1 minutes=15 title="Training puts knowledge into the model" outcomes=U2.LO1
@myth: During training, the model is given facts and rules, which it then stores.
@fact: During training, only parameter values change, step by step, so that the loss on the training examples falls. What the model later does follows entirely from these numbers.

This matters for teaching: if pupils picture training as "telling the computer facts", they will expect it to apply those facts reliably. Picturing training as fitting parameters to examples explains why a model can be confidently wrong on unusual inputs.
:::

::: activity id=U2.a1 minutes=25 title="Data diet: one outlier, many effects" outcomes=U2.LO3 sources=hastie2009
Use the line-fitting simulation above.

1. Without the outlier, run 40 steps and note *w*, *b* and the loss.
2. Switch on the outlier, reset, run 40 steps again. Note the new values.
3. Increase the noise to 0.5 and compare once more.

Squared distances give far-away points a large weight in the loss, so a single extreme point can move the fitted line considerably [@hastie2009, ch. 10.6]. The model is shaped by exactly the data it is given.
@output: A small before/after table and two sentences: what changed, and why.
:::

::: reflection id=U2.f1 minutes=15 title="Steps, not insight" outcomes=U2.LO1,U2.LO2
@prompt: How would you have described "training an AI" before this unit? Which word would you now replace in that description, and with what?
:::

::: transfer id=U2.t1 minutes=20 title="Fitting a line in a maths or science lesson" outcomes=U2.LO1,U2.LO3
Line fitting is already in many curricula (measurement series in physics, regression in statistics). It is a natural bridge to "how AI learns":

- Pupils fit a line to their own measurements by eye, then compare with the line found by gradient descent.
- The loss landscape shows that "the computer learned" means "the computer searched for good numbers".
- The outlier experiment opens a discussion about data quality: whose measurements are in the data?

Keep the vocabulary consistent: *parameter, loss, step, learning rate.*
:::

::: evidence id=U2.e1 minutes=60 title="Lab report: training as optimisation" criteria=U2.K1,U2.K2,U2.K3
@task: Write a short lab report with three parts:

**A. What training is** – 150–250 words: parameters, loss and gradient-descent steps, illustrated with a screenshot of the loss landscape and the path of the steps.

**B. Learning-rate experiment** – a table with at least three learning rates (what happened, final loss) and an explanation of the behaviours.

**C. Data experiment** – the outlier comparison (before/after values) and why the line moved.
@output: One PDF or Markdown file (max. 2 pages) in your portfolio, file name `U2_<your name>`.
:::

::: summary id=U2.z1 minutes=10 title="Summary" outcomes=U2.LO1,U2.LO2,U2.LO3
- A model is defined by its **parameters**; the **loss** measures how wrong it is.
- **Gradient descent** repeats: slope → step against it.
- The **learning rate** decides between slow progress, steady convergence and overshooting.
- The trained parameters reflect the **training data** – including outliers.

@key: "Trained" means: parameters were adjusted step by step until the loss on the training data was small.
:::
