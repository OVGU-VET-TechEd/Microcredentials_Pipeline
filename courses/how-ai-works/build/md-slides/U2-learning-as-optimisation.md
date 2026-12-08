<!--
author:   ⟨Name⟩
email:    ⟨mail⟩
version:  0.0.0-draft
language: en
narrator: US English Female
mode:     Presentation
comment:  A self-learning micro-credential for future teachers
-->

# U2 · Learning as Optimisation

    --{{0}}--
Learning as Optimisation. Unit 2 of 5.

**How AI Works: Concepts You Can See, Change and Teach** · Unit 2/5 · 6 h

What "the model was trained" means – parameters, a loss, and many small steps downhill.

## Learning outcomes

    --{{0}}--
Learning outcomes.

- **U2.LO1** describe training as reducing an error measure (loss) by adjusting parameters
- **U2.LO2** predict and explain the effect of the learning rate on gradient descent (too small, suitable, too large)
- **U2.LO3** explain how the choice of training data, including outliers, changes the trained parameters

## What happens when a model is 'trained'?

    --{{0}}--
News reports say a model "was trained for weeks on thousands of computers".

News reports say a model "was trained for weeks on thousands of computers". It sounds like schooling. In fact, training is a precisely defined computation: a long series of small numerical adjustments, each one chosen to make a single number – the **loss** – a little smaller.

In this unit you will do these adjustments yourself, then let the computer take over, and find out why the size of each step matters so much.

## Parameters and loss

    --{{0}}--
Every model has parameters: numbers that determine its output.

- **Parameters** = the numbers inside a model (line: *w*, *b*).
- **Loss** = one number for "how wrong": mean squared error (Hastie et al., 2009).
- **Training** = search for the parameters with the lowest loss.
- Picture: a **loss landscape** – we look for the lowest valley.


    --{{1}}--
Training does not store facts; it changes parameter values so that the loss gets smaller.

      {{1}}
> [!NOTE] Key message
> Training does not store facts; it changes parameter values so that the loss gets smaller.

## Fit a line – by hand, then by gradient descent

    --{{0}}--
Look at the points and the current line. In which direction would you move the slope w and the intercept b? Where on the right-hand loss landscape do you expect the best line to lie?

**Predict:**

Look at the points and the current line. In which direction would you move the slope *w* and the intercept *b*? Where on the right-hand loss landscape do you expect the best line to lie?

    --{{1}}--
Move w and b by hand until the loss is as small as you can get it. Note the loss. Press reset, then 1 training step five times and watch the orange dot on the landscape. Press run 40 steps. Switch on add one extreme outlier and repeat from the start. Where does the line end up now?

      {{1}}
****************************************

<iframe src="simulations/line-fit.html?w=-1&b=2" title="Training = going downhill on the loss" style="width:100%;height:640px;border:0;"></iframe>

**Observe:**

1. Move *w* and *b* by hand until the loss is as small as you can get it. Note the loss.
2. Press **reset**, then **1 training step** five times and watch the orange dot on the landscape.
3. Press **run 40 steps**.
4. Switch on **add one extreme outlier** and repeat from the start. Where does the line end up now?

[Open in a new tab](simulations/line-fit.html?w=-1&b=2) · <small>If this does not load: Draw 6 points that roughly lie on a line. Lay a ruler on them in three positions and add up the squared vertical distances each time. The position with the smallest sum is the best fit.</small>

****************************************

    --{{2}}--
Why does every automatic step lower the loss? Why does a single outlier pull the line so strongly? (Hint: what happens to a distance when it is squared?)

      {{2}}
****************************************

**Explain:**

Why does every automatic step lower the loss? Why does a single outlier pull the line so strongly? (Hint: what happens to a distance when it is squared?)

****************************************

## Gradient descent: small steps downhill

    --{{0}}--
Imagine standing on the loss landscape in fog.

- Gradient descent: slope → step against it → repeat.
- *new = old − learning rate × slope*
- Learning rate: too small = slow · suitable = steady · too large = overshoot / diverge.
- Local minima · momentum · backpropagation for large networks (Rumelhart et al., 1986).

## The learning rate experiment

    --{{0}}--
The curve has two valleys. The start is at 3. With learning rate 0.1, where will the parameter end up after 20 steps? And with learning rate 1.0?

**Predict:**

The curve has two valleys. The start is at 3. With learning rate 0.1, where will the parameter end up after 20 steps? And with learning rate 1.0?

    --{{1}}--
Run the experiment with learning rates 0.02, 0.1, 0.5 and 1.2 (press animate each time). Then start at −3.5. Finally, set the start back to 3, learning rate 0.1 and raise the momentum to 0.9.

      {{1}}
****************************************

<iframe src="simulations/gradient-descent.html?lr=0.1&start=3" title="Learning rate: steps down a loss curve" style="width:100%;height:560px;border:0;"></iframe>

**Observe:**

Run the experiment with learning rates 0.02, 0.1, 0.5 and 1.2 (press **animate** each time). Then start at −3.5. Finally, set the start back to 3, learning rate 0.1 and raise the momentum to 0.9.

[Open in a new tab](simulations/gradient-descent.html?lr=0.1&start=3) · <small>If this does not load: Draw a curve with two valleys. Put a coin on one side and move it a fixed fraction of the slope downhill, again and again. Try small and large fractions.</small>

****************************************

    --{{2}}--
Fill in a table: learning rate · what happened · final loss. Explain the three typical behaviours (slow, converging, overshooting). Why does momentum change which valley the parameter reaches?

      {{2}}
****************************************

**Explain:**

Fill in a table: learning rate · what happened · final loss. Explain the three typical behaviours (slow, converging, overshooting). Why does momentum change which valley the parameter reaches?

****************************************

## Why momentum really works (Distill)

    --{{0}}--
An interactive article with sliders for step size and momentum on a real optimisation problem . It shows the same behaviours as your experiment in a richer setting. The mathematics is optional – the first interactive figure is enough.

**Why this resource:**

An interactive article with sliders for step size and momentum on a real optimisation problem (Goh, 2017). It shows the same behaviours as your experiment in a richer setting. The mathematics is optional – the first interactive figure is enough.

**[Open the website: Why momentum really works (Distill)](https://distill.pub/2017/momentum/)**

    --{{1}}--
Use only the first interactive figure. Find one step size where the path converges smoothly and one where it oscillates. Then raise the momentum. Note which of your observations from the learning-rate experiment you can see again.

      {{1}}
****************************************

**Your task:**

Use only the first interactive figure. Find one step size where the path converges smoothly and one where it oscillates. Then raise the momentum. Note which of your observations from the learning-rate experiment you can see again.

<small>If this does not load: Re-run the learning-rate experiment with momentum 0, 0.5 and 0.9 at learning rate 0.05 and compare the number of steps needed to settle.</small>

****************************************

## Training puts knowledge into the model

    --{{0}}--
During training, the model is given facts and rules, which it then stores.

> **Common belief:** During training, the model is given facts and rules, which it then stores.

    --{{1}}--
During training, only parameter values change, step by step, so that the loss on the training examples falls. What the model later does follows entirely from these numbers. This matters for teaching: if pupils picture training as "telling the computer facts", they will expect it to apply those facts reliably. Picturing training as fitting parameters to examples explains why a model can be confidently wrong on unusual inputs.

      {{1}}
****************************************

**More accurate:**

During training, only parameter values change, step by step, so that the loss on the training examples falls. What the model later does follows entirely from these numbers.

This matters for teaching: if pupils picture training as "telling the computer facts", they will expect it to apply those facts reliably. Picturing training as fitting parameters to examples explains why a model can be confidently wrong on unusual inputs.



****************************************

## Activity: Data diet: one outlier, many effects

    --{{0}}--
Use the line-fitting simulation above.

Use the line-fitting simulation above.

1. Without the outlier, run 40 steps and note *w*, *b* and the loss.
2. Switch on the outlier, reset, run 40 steps again. Note the new values.
3. Increase the noise to 0.5 and compare once more.

Squared distances give far-away points a large weight in the loss, so a single extreme point can move the fitted line considerably (Hastie et al., 2009, ch. 10.6). The model is shaped by exactly the data it is given.


**Output:**

A small before/after table and two sentences: what changed, and why.

## Reflection: Steps, not insight

    --{{0}}--
How would you have described "training an AI" before this unit? Which word would you now replace in that description, and with what?

> How would you have described "training an AI" before this unit? Which word would you now replace in that description, and with what?

## In your classroom: Fitting a line in a maths or science lesson

    --{{0}}--
Line fitting is already in many curricula (measurement series in physics, regression in statistics).

Line fitting is already in many curricula (measurement series in physics, regression in statistics). It is a natural bridge to "how AI learns":

- Pupils fit a line to their own measurements by eye, then compare with the line found by gradient descent.
- The loss landscape shows that "the computer learned" means "the computer searched for good numbers".
- The outlier experiment opens a discussion about data quality: whose measurements are in the data?

Keep the vocabulary consistent: *parameter, loss, step, learning rate.*

## Evidence task: Lab report: training as optimisation

    --{{0}}--
Evidence task. Lab report: training as optimisation.

Write a short lab report with three parts:

**A. What training is** – 150–250 words: parameters, loss and gradient-descent steps, illustrated with a screenshot of the loss landscape and the path of the steps.

**B. Learning-rate experiment** – a table with at least three learning rates (what happened, final loss) and an explanation of the behaviours.

**C. Data experiment** – the outlier comparison (before/after values) and why the line moved.

**Output:**

One PDF or Markdown file (max. 2 pages) in your portfolio, file name `U2_<your name>`.

<small>Criteria: U2.K1, U2.K2, U2.K3</small>

## Summary

    --{{0}}--
A model is defined by its parameters; the loss measures how wrong it is.

- A model is defined by its **parameters**; the **loss** measures how wrong it is.
- **Gradient descent** repeats: slope → step against it.
- The **learning rate** decides between slow progress, steady convergence and overshooting.
- The trained parameters reflect the **training data** – including outliers.


    --{{1}}--
"Trained" means: parameters were adjusted step by step until the loss on the training data was small.

      {{1}}
> [!IMPORTANT] Key message
> "Trained" means: parameters were adjusted step by step until the loss on the training data was small.


## Sources

    --{{0}}--
Sources.

1. Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The elements of statistical learning: Data mining, inference, and prediction* (2nd ed.). Springer. <https://doi.org/10.1007/978-0-387-84858-7>
2. Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep learning*. MIT Press. <https://www.deeplearningbook.org>
3. Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature, 323*, 533–536. <https://doi.org/10.1038/323533a0>
4. Goh, G. (2017). Why momentum really works. *Distill*. <https://doi.org/10.23915/distill.00006>

<small>Draft · core content not yet released (no QA record) · 2026-11-30</small>
