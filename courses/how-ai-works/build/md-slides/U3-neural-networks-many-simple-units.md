<!--
author:   ⟨Name⟩
email:    ⟨mail⟩
version:  0.0.0-draft
language: en
narrator: US English Female
mode:     Presentation
comment:  A self-learning micro-credential for future teachers
-->

# U3 · Neural Networks: Many Simple Units

    --{{0}}--
Neural Networks: Many Simple Units. Unit 3 of 5.

**How AI Works: Concepts You Can See, Change and Teach** · Unit 3/5 · 6 h

One artificial neuron draws one straight line. Layers of them combine lines into almost any border.

## Learning outcomes

    --{{0}}--
Learning outcomes.

- **U3.LO1** describe an artificial neuron as weighted sum plus bias followed by an activation function, and relate it to a straight decision boundary
- **U3.LO2** explain with the XOR example why a layer of neurons can represent decisions that a single neuron cannot
- **U3.LO3** describe what a trained network is and does in accurate, non-anthropomorphic language

## Why is it called a 'neural' network?

    --{{0}}--
"Artificial neural networks work like the human brain" – this sentence appears in many school books and news articles.

"Artificial neural networks work like the human brain" – this sentence appears in many school books and news articles. The name does come from a loose analogy with nerve cells. But the units inside a network are simple arithmetic: multiply, add, apply a fixed function (Goodfellow et al., 2016, ch. 1).

In this unit you will compute one such unit by hand, find a task it cannot solve, and watch a small network solve it. At the end you should be able to say precisely what a network is – and what it is not.

## One artificial neuron

    --{{0}}--
An artificial neuron takes several input numbers x₁, x₂, … and computes: a weighted sum plus a bias: z = w₁·x₁ + w₂·x₂ + b an activation function applied to z, e.g.

- *z = w₁·x₁ + w₂·x₂ + b* → activation (step · sigmoid · ReLU)
- Weights and bias = parameters, found by training.
- *z = 0* is a **straight line** → one neuron = one straight border.
- Rosenblatt's perceptron, 1958 (Rosenblatt, 1958)


    --{{1}}--
One neuron computes a weighted sum and draws exactly one straight decision border.

      {{1}}
> [!NOTE] Key message
> One neuron computes a weighted sum and draws exactly one straight decision border.

## AND, OR – and the XOR problem

    --{{0}}--
For AND, only the corner (1, 1) should give 1. Which bias would you need with w₁ = w₂ = 1? For XOR, (0, 1) and (1, 0) give 1, the other two corners give 0. Can you draw one straight line on paper that separates them?

**Predict:**

For AND, only the corner (1, 1) should give 1. Which bias would you need with w₁ = w₂ = 1? For XOR, (0, 1) and (1, 0) give 1, the other two corners give 0. Can you draw one straight line on paper that separates them?

    --{{1}}--
Solve AND, then OR, then NAND by changing the weights and the bias. Read the formula box for one corner each time. Switch to XOR and try for a few minutes. Press try 5 000 random weight settings – for XOR and for AND.

      {{1}}
****************************************

<iframe src="simulations/neuron.html?task=and&w1=1&w2=1&bias=-0.5" title="One artificial neuron" style="width:100%;height:600px;border:0;"></iframe>

**Observe:**

1. Solve AND, then OR, then NAND by changing the weights and the bias. Read the formula box for one corner each time.
2. Switch to XOR and try for a few minutes.
3. Press **try 5 000 random weight settings** – for XOR and for AND.

[Open in a new tab](simulations/neuron.html?task=and&w1=1&w2=1&bias=-0.5) · <small>If this does not load: Draw the square with corners (0,0), (0,1), (1,0), (1,1). Colour the corners for AND, OR and XOR. Try to separate the colours with one straight line each time.</small>

****************************************

    --{{2}}--
Why can one neuron reach at most 3 of 4 on XOR, whatever the weights? Connect your answer to the straight line.

      {{2}}
****************************************

**Explain:**

Why can one neuron reach at most 3 of 4 on XOR, whatever the weights? Connect your answer to the straight line.

****************************************

## Layers: combining straight borders

    --{{0}}--
The way out is to connect neurons in layers.

- Hidden layer: each neuron = one straight border.
- Output neuron combines the borders → XOR needs two (Goodfellow et al., 2016).
- More hidden neurons → more complex regions.
- All weights trained together (backpropagation) (Rumelhart et al., 1986).


    --{{1}}--
A network gets its flexibility from combining many simple borders – not from any single clever unit.

      {{1}}
> [!NOTE] Key message
> A network gets its flexibility from combining many simple borders – not from any single clever unit.

## Watch a small network learn

    --{{0}}--
The network starts with 1 hidden neuron on the XOR data. After training, what share of the points will it classify correctly? How many hidden neurons will it need – and how many for the circle data?

**Predict:**

The network starts with 1 hidden neuron on the XOR data. After training, what share of the points will it classify correctly? How many hidden neurons will it need – and how many for the circle data?

    --{{1}}--
Train with 1 hidden neuron; note the result. Set 2 hidden neurons, press new start, train. Repeat with a few different start values. Switch to circle in a ring and find the smallest number of hidden neurons that reaches 95 %. Keep "show each hidden neuron's line" on.

      {{1}}
****************************************

<iframe src="simulations/tiny-network.html?data=xor&hidden=1" title="A tiny neural network learns" style="width:100%;height:640px;border:0;"></iframe>

**Observe:**

1. Train with 1 hidden neuron; note the result.
2. Set 2 hidden neurons, press **new start**, train. Repeat with a few different start values.
3. Switch to *circle in a ring* and find the smallest number of hidden neurons that reaches > 95 %. Keep "show each hidden neuron's line" on.

[Open in a new tab](simulations/tiny-network.html?data=xor&hidden=1) · <small>If this does not load: Use the neuron sketch from before: draw two or three straight lines on the XOR square and combine them with a rule (e.g. "between the two lines = 1"). That combination is what the hidden layer does.</small>

****************************************

    --{{2}}--
How do the dashed lines (one per hidden neuron) explain the shape of the coloured region? Why does the same network sometimes fail with an unlucky start?

      {{2}}
****************************************

**Explain:**

How do the dashed lines (one per hidden neuron) explain the shape of the coloured region? Why does the same network sometimes fail with an unlucky start?

****************************************

## TensorFlow Playground

    --{{0}}--
A browser tool in which you design a small network – layers, neurons, activation, learning rate – and watch it train on 2D data sets . It extends the simulation above to several hidden layers.

**Why this resource:**

A browser tool in which you design a small network – layers, neurons, activation, learning rate – and watch it train on 2D data sets (Smilkov et al., 2017). It extends the simulation above to several hidden layers.

**[Open the website: TensorFlow Playground](https://playground.tensorflow.org)**

    --{{1}}--
Choose the spiral data set. Start with one hidden layer of 2 neurons and train. Add neurons and layers step by step until the network separates the spiral. Hover over single neurons to see their borders. Note your smallest working architecture and what happens with a very large learning rate.

      {{1}}
****************************************

**Your task:**

Choose the *spiral* data set. Start with one hidden layer of 2 neurons and train. Add neurons and layers step by step until the network separates the spiral. Hover over single neurons to see their borders. Note your smallest working architecture and what happens with a very large learning rate.

<small>If this does not load: Repeat the circle experiment in the small-network simulation with noise 0.4 and describe how many hidden neurons are needed and how the region changes.</small>

****************************************

## A neural network works like a brain

    --{{0}}--
Artificial neural networks work like the human brain; that is why they can understand things.

> **Common belief:** Artificial neural networks work like the human brain; that is why they can understand things.

    --{{1}}--
Artificial neurons are inspired by a very simplified picture of nerve cells, but they are arithmetic units whose weights are set by an optimisation procedure. Similarity of the name is not similarity of the mechanism . For pupils, a good formulation is: "A neural network is a large calculation with many adjustable numbers. Training sets the numbers so that the outputs fit the examples."

      {{1}}
****************************************

**More accurate:**

Artificial neurons are inspired by a very simplified picture of nerve cells, but they are arithmetic units whose weights are set by an optimisation procedure. Similarity of the name is not similarity of the mechanism (Goodfellow et al., 2016, ch. 1).

For pupils, a good formulation is: *"A neural network is a large calculation with many adjustable numbers. Training sets the numbers so that the outputs fit the examples."*



****************************************

## Saying it precisely

    --{{0}}--
How we describe a system shapes what people expect of it.

How we describe a system shapes what people expect of it. Descriptions that attribute understanding or intention to a model – "the network knows that this is a cat", "the AI thinks", "it wants to help" – invite trust that the mechanism does not justify (Bender et al., 2021).

| Anthropomorphic | Precise |
|---|---|
| The network knows it is a cat. | The network outputs a high value for the class "cat" for this image. |
| The AI learned what a tumour is. | The model's parameters were fitted to labelled scans; it outputs "tumour" for inputs similar to those examples. |
| The network decided to reject the application. | The output fell below the threshold set for acceptance. |

Precise language is not pedantry: it tells the listener where the output comes from and therefore where it can fail.


    --{{1}}--
Describe what is computed from what – not what the system supposedly knows or wants.

      {{1}}
> [!NOTE] Key message
> Describe what is computed from what – not what the system supposedly knows or wants.

## Reflection: Your own wording

    --{{0}}--
Find one sentence about AI in a recent news article, textbook or advert that sounds as if the system understands or wants something. Rewrite it precisely. What changes for a reader?

> Find one sentence about AI in a recent news article, textbook or advert that sounds as if the system understands or wants something. Rewrite it precisely. What changes for a reader?

## In your classroom: The XOR lesson

    --{{0}}--
The XOR problem works well as an unplugged lesson in maths, computer science or physics (grade 9 upwards): Pupils play "neuron": with a ruler they separate the corners of a square for AND and OR.

The XOR problem works well as an unplugged lesson in maths, computer science or physics (grade 9 upwards):

1. Pupils play "neuron": with a ruler they separate the corners of a square for AND and OR.
2. XOR: no single ruler position works – pupils articulate why.
3. Two rulers and a combining rule solve it: this is a hidden layer.
4. Only then show the simulation, which does the same with numbers.

This order – doing the mechanism by hand before seeing it automated – prevents the impression that something mysterious happens inside the computer.

## Evidence task: Explainer: from one neuron to a network

    --{{0}}--
Evidence task. Explainer: from one neuron to a network.

Produce an explainer (text with annotated screenshots, or a short slide sequence) with three parts:

**A. One neuron** – your weights and bias for AND or OR, with the computation of *z* and the output for one corner.

**B. XOR** – evidence that one neuron cannot reach 4 of 4 and that a network with a hidden layer can; explanation with the dashed border lines.

**C. Precise language** – a final paragraph that describes what the trained network is, without anthropomorphic claims.

**Output:**

PDF or Markdown (max. 2 pages) or 4–6 slides in your portfolio, file name `U3_<your name>`.

<small>Criteria: U3.K1, U3.K2, U3.K3</small>

## Summary

    --{{0}}--
One artificial neuron: weighted sum + bias → activation → one straight border.

- One artificial neuron: weighted sum + bias → activation → **one straight border**.
- XOR cannot be separated by one straight line → one neuron fails (Minsky & Papert, 1969).
- A hidden layer combines several borders; more neurons → more complex regions.
- Precise language: describe computation and training, not knowing or wanting.


    --{{1}}--
Neural networks are many simple, trained calculations combined – their flexibility comes from the combination.

      {{1}}
> [!IMPORTANT] Key message
> Neural networks are many simple, trained calculations combined – their flexibility comes from the combination.


## Sources

    --{{0}}--
Sources.

1. Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep learning*. MIT Press. <https://www.deeplearningbook.org>
2. Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain. *Psychological Review, 65*(6), 386–408. <https://doi.org/10.1037/h0042519>
3. Minsky, M., & Papert, S. (1969). *Perceptrons: An introduction to computational geometry*. MIT Press.
4. Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature, 323*, 533–536. <https://doi.org/10.1038/323533a0>
5. Smilkov, D., Carter, S., Sculley, D., Viégas, F. B., & Wattenberg, M. (2017). *Direct-manipulation visualization of deep networks* (arXiv:1708.03788). arXiv. <https://arxiv.org/abs/1708.03788>
6. Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? *Proceedings of FAccT '21*, 610–623. <https://doi.org/10.1145/3442188.3445922>

<small>Draft · core content not yet released (no QA record) · 2026-11-30</small>
