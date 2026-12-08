---
unit: U3
---

::: hook id=U3.h1 minutes=15 title="Why is it called a 'neural' network?" outcomes=U3.LO1,U3.LO3 sources=goodfellow2016
"Artificial neural networks work like the human brain" – this sentence appears in many school books and news articles. The name does come from a loose analogy with nerve cells. But the units inside a network are simple arithmetic: multiply, add, apply a fixed function [@goodfellow2016, ch. 1].

In this unit you will compute one such unit by hand, find a task it cannot solve, and watch a small network solve it. At the end you should be able to say precisely what a network is – and what it is not.
:::

::: concept id=U3.c1 minutes=30 title="One artificial neuron" outcomes=U3.LO1 sources=rosenblatt1958,goodfellow2016
An artificial neuron takes several input numbers *x₁, x₂, …* and computes:

1. a **weighted sum** plus a **bias**: *z = w₁·x₁ + w₂·x₂ + b*
2. an **activation function** applied to *z*, e.g.
   - *step*: output 1 if *z* ≥ 0, else 0
   - *sigmoid*: a smooth curve from 0 to 1
   - *ReLU*: 0 for negative *z*, otherwise *z*

The weights *w* and the bias *b* are parameters – exactly like *w* and *b* of the line in U2 – and are found by training.

With two inputs, all points where *z = 0* form a **straight line** in the input plane. On one side the neuron outputs (close to) 1, on the other side (close to) 0. A single neuron therefore always separates its inputs with one straight border. This is the perceptron that Rosenblatt described in 1958 [@rosenblatt1958; @goodfellow2016, ch. 6].

@slide: - *z = w₁·x₁ + w₂·x₂ + b* → activation (step · sigmoid · ReLU)
- Weights and bias = parameters, found by training.
- *z = 0* is a **straight line** → one neuron = one straight border.
- Rosenblatt's perceptron, 1958 [@rosenblatt1958]

@key: One neuron computes a weighted sum and draws exactly one straight decision border.
:::

::: simulation id=U3.s1 minutes=55 title="AND, OR – and the XOR problem" sim=neuron preset="task=and&w1=1&w2=1&bias=-0.5" outcomes=U3.LO1,U3.LO2 sources=minsky1969
@predict: For AND, only the corner (1, 1) should give 1. Which bias would you need with w₁ = w₂ = 1? For XOR, (0, 1) and (1, 0) give 1, the other two corners give 0. Can you draw one straight line on paper that separates them?
@observe:
1. Solve AND, then OR, then NAND by changing the weights and the bias. Read the formula box for one corner each time.
2. Switch to XOR and try for a few minutes.
3. Press **try 5 000 random weight settings** – for XOR and for AND.
@explain: Why can one neuron reach at most 3 of 4 on XOR, whatever the weights? Connect your answer to the straight line.
@params: That single-layer perceptrons cannot represent functions like XOR was shown by Minsky and Papert in 1969 – a result that slowed neural-network research for years [@minsky1969].
@fallback: Draw the square with corners (0,0), (0,1), (1,0), (1,1). Colour the corners for AND, OR and XOR. Try to separate the colours with one straight line each time.
:::

::: concept id=U3.c2 minutes=25 title="Layers: combining straight borders" outcomes=U3.LO2 sources=goodfellow2016,rumelhart1986
The way out is to connect neurons in **layers**. Each neuron of a **hidden layer** draws its own straight border. An **output neuron** then computes a weighted sum of the hidden neurons' outputs. In this way, several straight borders are combined – for XOR, two lines suffice: "between the two lines = 1" [@goodfellow2016, ch. 6.1].

With more hidden neurons, more borders can be combined into curved or closed regions. Networks with enough hidden units can approximate a very wide range of functions [@goodfellow2016, ch. 6.4].

The weights of all layers are found together by gradient descent; backpropagation computes how the loss changes with every single weight [@rumelhart1986]. Large modern networks follow the same principle with many layers and billions of weights.

@slide: - Hidden layer: each neuron = one straight border.
- Output neuron combines the borders → XOR needs two [@goodfellow2016].
- More hidden neurons → more complex regions.
- All weights trained together (backpropagation) [@rumelhart1986].

@key: A network gets its flexibility from combining many simple borders – not from any single clever unit.
:::

::: simulation id=U3.s2 minutes=60 title="Watch a small network learn" sim=tiny-network preset="data=xor&hidden=1" outcomes=U3.LO2 sources=goodfellow2016
@predict: The network starts with 1 hidden neuron on the XOR data. After training, what share of the points will it classify correctly? How many hidden neurons will it need – and how many for the circle data?
@observe:
1. Train with 1 hidden neuron; note the result.
2. Set 2 hidden neurons, press **new start**, train. Repeat with a few different start values.
3. Switch to *circle in a ring* and find the smallest number of hidden neurons that reaches > 95 %. Keep "show each hidden neuron's line" on.
@explain: How do the dashed lines (one per hidden neuron) explain the shape of the coloured region? Why does the same network sometimes fail with an unlucky start?
@fallback: Use the neuron sketch from before: draw two or three straight lines on the XOR square and combine them with a rule (e.g. "between the two lines = 1"). That combination is what the hidden layer does.
:::

::: resource id=U3.r1 minutes=40 title="TensorFlow Playground" url=https://playground.tensorflow.org accessed=2026-11-30 outcomes=U3.LO2 sources=smilkov2017
@purpose: A browser tool in which you design a small network – layers, neurons, activation, learning rate – and watch it train on 2D data sets [@smilkov2017]. It extends the simulation above to several hidden layers.
@task: Choose the *spiral* data set. Start with one hidden layer of 2 neurons and train. Add neurons and layers step by step until the network separates the spiral. Hover over single neurons to see their borders. Note your smallest working architecture and what happens with a very large learning rate.
@fallback: Repeat the circle experiment in the small-network simulation with noise 0.4 and describe how many hidden neurons are needed and how the region changes.
:::

::: misconception id=U3.m1 minutes=15 title="A neural network works like a brain" outcomes=U3.LO3 sources=goodfellow2016
@myth: Artificial neural networks work like the human brain; that is why they can understand things.
@fact: Artificial neurons are inspired by a very simplified picture of nerve cells, but they are arithmetic units whose weights are set by an optimisation procedure. Similarity of the name is not similarity of the mechanism [@goodfellow2016, ch. 1].

For pupils, a good formulation is: *"A neural network is a large calculation with many adjustable numbers. Training sets the numbers so that the outputs fit the examples."*
:::

::: concept id=U3.c3 minutes=20 title="Saying it precisely" outcomes=U3.LO3 sources=bender2021 lint=off
How we describe a system shapes what people expect of it. Descriptions that attribute understanding or intention to a model – "the network knows that this is a cat", "the AI thinks", "it wants to help" – invite trust that the mechanism does not justify [@bender2021].

| Anthropomorphic | Precise |
|---|---|
| The network knows it is a cat. | The network outputs a high value for the class "cat" for this image. |
| The AI learned what a tumour is. | The model's parameters were fitted to labelled scans; it outputs "tumour" for inputs similar to those examples. |
| The network decided to reject the application. | The output fell below the threshold set for acceptance. |

Precise language is not pedantry: it tells the listener where the output comes from and therefore where it can fail.

@key: Describe what is computed from what – not what the system supposedly knows or wants.
:::

::: reflection id=U3.f1 minutes=15 title="Your own wording" outcomes=U3.LO3 lint=off
@prompt: Find one sentence about AI in a recent news article, textbook or advert that sounds as if the system understands or wants something. Rewrite it precisely. What changes for a reader?
:::

::: transfer id=U3.t1 minutes=20 title="The XOR lesson" outcomes=U3.LO1,U3.LO2
The XOR problem works well as an unplugged lesson in maths, computer science or physics (grade 9 upwards):

1. Pupils play "neuron": with a ruler they separate the corners of a square for AND and OR.
2. XOR: no single ruler position works – pupils articulate why.
3. Two rulers and a combining rule solve it: this is a hidden layer.
4. Only then show the simulation, which does the same with numbers.

This order – doing the mechanism by hand before seeing it automated – prevents the impression that something mysterious happens inside the computer.
:::

::: evidence id=U3.e1 minutes=55 title="Explainer: from one neuron to a network" criteria=U3.K1,U3.K2,U3.K3
@task: Produce an explainer (text with annotated screenshots, or a short slide sequence) with three parts:

**A. One neuron** – your weights and bias for AND or OR, with the computation of *z* and the output for one corner.

**B. XOR** – evidence that one neuron cannot reach 4 of 4 and that a network with a hidden layer can; explanation with the dashed border lines.

**C. Precise language** – a final paragraph that describes what the trained network is, without anthropomorphic claims.
@output: PDF or Markdown (max. 2 pages) or 4–6 slides in your portfolio, file name `U3_<your name>`.
:::

::: summary id=U3.z1 minutes=10 title="Summary" outcomes=U3.LO1,U3.LO2,U3.LO3
- One artificial neuron: weighted sum + bias → activation → **one straight border**.
- XOR cannot be separated by one straight line → one neuron fails [@minsky1969].
- A hidden layer combines several borders; more neurons → more complex regions.
- Precise language: describe computation and training, not knowing or wanting.

@key: Neural networks are many simple, trained calculations combined – their flexibility comes from the combination.
:::
