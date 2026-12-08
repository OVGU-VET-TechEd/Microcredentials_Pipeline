---
unit: U4
---

::: hook id=U4.h1 minutes=15 title="A confident answer – and it is wrong" outcomes=U4.LO3
A pupil asks a chatbot for the source of a quotation for her presentation. The chatbot gives an author, a book title and a page number. The text reads well. The book does not exist.

Was that a lie? A glitch? Or a predictable result of how the system produces text? By the end of this unit you will have built a tiny text generator that makes the same kind of error – and you will be able to explain why.
:::

::: concept id=U4.c1 minutes=30 title="Tokens and next-token probabilities" outcomes=U4.LO1 sources=jurafsky2025,vaswani2017
A language model works with **tokens**: words, parts of words or punctuation marks. The text "Mars is a red planet." might be split into *Mars · is · a · red · planet · .*

At its core, a language model does one thing: given the tokens so far (the **context**), it computes a **probability for every possible next token** [@jurafsky2025, ch. 3]. To write text, this step is repeated: choose one token, append it to the context, compute the probabilities again.

The simplest language models, **n-gram models**, get these probabilities by counting in a training text which token followed which context. Your simulation is such a model. Large language models replace counting with a neural network (a *transformer*) that has billions of parameters and can take thousands of previous tokens into account [@vaswani2017]. Its parameters are trained, with gradient descent as in U2, to predict the next token in huge amounts of text.

The principle stays the same: **context in, probabilities for the next token out**.

@slide: - Text → **tokens** (words, word pieces, punctuation).
- Model: context → **probability for every next token** [@jurafsky2025].
- Writing = choose a token, append, repeat.
- n-gram: counting · LLM: transformer with billions of trained parameters [@vaswani2017].

@key: A language model computes probabilities for the next token from the context – and writes by repeating this step.
:::

::: simulation id=U4.s1 minutes=60 title="Build your own next-token machine" sim=next-token preset="corpus=space&context=1" outcomes=U4.LO1,U4.LO3 sources=jurafsky2025
@predict: The model was "trained" on 12 true sentences about space. It only uses counts of which token followed which. Will all generated sentences be true? Will they all be copies of the training sentences?
@observe:
1. Press **next token** several times and watch the probability bars change with the context.
2. Press **10 sentences**. Count the copies and the new recombinations.
3. Set the context length to 2 and 3 and generate again.
4. Choose *my own text* and write 8–10 true sentences on a school topic of your choice; generate 10 sentences.
@explain: Pick one new sentence that is false (e.g. "the earth orbits the moon"). Explain, step by step from the probability bars, how the model produced it. Why does a longer context produce more copies and fewer new sentences?
@fallback: Write 8 short true sentences on a sheet. Cut them into words. Start with "the" and always pick a word that followed the current word somewhere in your sentences. Check each new sentence: is it in your list? Is it true?
:::

::: concept id=U4.c2 minutes=20 title="From probabilities to a choice: sampling and temperature" outcomes=U4.LO2 sources=holtzman2020
The model delivers a probability distribution; a **decoding** procedure picks the actual token.

- **Greedy:** always take the most likely token. Output is predictable but tends to be repetitive [@holtzman2020].
- **Sampling:** draw a token at random according to the probabilities. Output is more varied.
- **Temperature** reshapes the distribution before drawing: low temperature makes likely tokens even more likely (close to greedy), high temperature flattens the distribution so that unlikely tokens are chosen more often.
- **Top-k / top-p** restrict the draw to the most likely candidates [@holtzman2020].

The same model with the same question can therefore give different answers – the variation is built into the procedure.

@slide: - **Greedy:** always the top token → predictable, repetitive.
- **Sampling:** random draw by probability → varied.
- **Temperature:** low = sharper · high = flatter.
- **Top-k / top-p:** draw only among the best candidates [@holtzman2020].
:::

::: simulation id=U4.s2 minutes=40 title="Turn up the temperature" sim=temperature preset="T=1&context=homework" outcomes=U4.LO2
@predict: At temperature 1, "homework" has the highest probability. What will happen to its probability at temperature 0.2 and at 3? How often will "taxes" be drawn in 200 draws at each temperature?
@observe: Draw 200 words at temperatures 0.2, 1 and 3. Then set top-k to 2 and repeat at temperature 3. Switch to the *capital city* sentence: what do the probabilities of "Canberra" and "Sydney" mean for a factual question?
@explain: Explain in your own words what temperature does to the distribution and why a factual answer can change between two identical questions.
@fallback: Write six words on cards and give each a number of tickets (e.g. 8, 4, 2, 1, 1, 1). Draw a ticket blindly 20 times. Then make the differences bigger (square the numbers) or smaller (all cards nearly equal) and draw again.
:::

::: resource id=U4.r1 minutes=45 title="Transformer Explainer: a real language model in your browser" url=https://poloclub.github.io/transformer-explainer/ accessed=2026-11-30 outcomes=U4.LO1,U4.LO2 sources=cho2024
@purpose: Transformer Explainer runs a small real language model (GPT-2) in the browser and shows how it turns a text into probabilities for the next token, including a temperature slider [@cho2024]. It connects your toy model with a real one.
@task: Enter a sentence beginning of your own. 1. Look at the list of next-token probabilities at the end of the pipeline. 2. Change the temperature and watch the distribution. 3. Generate several continuations. Note one similarity and one difference to your next-token machine.
@fallback: Use the next-token machine with context length 3 and your own text, and compare it with context length 1: describe how more context changes the probabilities.
:::

::: concept id=U4.c3 minutes=25 title="Plausible is not the same as true" outcomes=U4.LO3 sources=ji2023,kalai2025,bender2021
Your next-token machine produced sentences that read well and are false. Nothing in the procedure checks truth: each token is chosen because it is a likely continuation **of the text so far**, not because the statement matches the world.

Large language models produce far more convincing text, but the generation step is the same. Output that is fluent but unsupported or false is called **hallucination** [@ji2023]. It is not an occasional malfunction but a structural consequence of generating plausible continuations. Kalai and colleagues argue that standard training and evaluation even reward confident guessing over admitting uncertainty [@kalai2025].

Some chatbots add retrieved documents or search results to the context. This can improve factual accuracy, but the answer is still generated token by token and can still misrepresent the source. Fluent text is therefore no evidence of correctness [@bender2021].

@slide: - Each token = a likely continuation of the **text**, not a checked fact.
- **Hallucination**: fluent but unsupported or false output [@ji2023].
- Structural, not a rare glitch – training rewards confident guessing [@kalai2025].
- Search/retrieval helps, but the answer is still generated.

@key: Language models generate plausible text; whether it is true must be checked outside the model.
:::

::: misconception id=U4.m1 minutes=15 title="The chatbot looks the answer up" outcomes=U4.LO3 sources=jurafsky2025
@myth: A chatbot answers by looking up the correct answer in a big database.
@fact: A language model generates its answer token by token from probabilities computed by its parameters. There is no table of stored answers. Facts that appear frequently in the training text often come out correctly – rare facts, exact numbers and references are where errors are most likely.

A useful test with pupils: ask a chatbot for the sources of a claim and check whether they exist.
:::

::: reflection id=U4.f1 minutes=15 title="Your own use of chatbots" outcomes=U4.LO2,U4.LO3
@prompt: In which of your own uses of a chatbot would a fluent but false answer have mattered most? What would you check, and how, after this unit?
:::

::: transfer id=U4.t1 minutes=20 title="A next-token lesson for pupils" outcomes=U4.LO1,U4.LO3
The paper version of the next-token machine needs no computer and works from grade 7:

1. Each group writes 8 true sentences about the current subject topic.
2. Cut into word cards; generate new sentences by the rule "pick a word that followed the current word".
3. Sort the results into *copied – new and true – new and false*.
4. Discussion: "What would a chatbot have to do to avoid the false ones?"

Pupils experience directly that fluent output is a by-product of the procedure – a stronger argument than any warning.
:::

::: evidence id=U4.e1 minutes=65 title="Generator lab notebook" criteria=U4.K1,U4.K2,U4.K3
@task: Document your work with the next-token machine on your **own** training text (8–12 true sentences on a school topic):

**A. Mechanism** – one generated sentence explained token by token with screenshots of the probability bars.

**B. Temperature** – generated output at three temperatures (e.g. 0.2, 1, 2.5) and an explanation of the differences.

**C. Fluent but false** – one generated sentence that is fluent and false, with a mechanistic explanation of how it arose, and one rule for pupils' use of chatbots that follows from it.
@output: One PDF or Markdown file (max. 2 pages) in your portfolio, file name `U4_<your name>`.
:::

::: summary id=U4.z1 minutes=10 title="Summary" outcomes=U4.LO1,U4.LO2,U4.LO3
- A language model computes **probabilities for the next token** from the context and writes by repeating this step.
- **Sampling** and **temperature** decide which token is actually chosen – variation is built in.
- Fluent output is a likely continuation, **not a checked fact**: hallucination is structural.

@key: Plausible text is the product; truth has to be checked separately.
:::
