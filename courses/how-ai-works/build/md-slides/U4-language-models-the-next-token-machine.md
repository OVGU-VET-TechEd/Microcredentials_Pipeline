<!--
author:   ⟨Name⟩
email:    ⟨mail⟩
version:  0.0.0-draft
language: en
narrator: US English Female
mode:     Presentation
comment:  A self-learning micro-credential for future teachers
-->

# U4 · Language Models: The Next-Token Machine

    --{{0}}--
Language Models: The Next-Token Machine. Unit 4 of 5.

**How AI Works: Concepts You Can See, Change and Teach** · Unit 4/5 · 6 h

How a chatbot writes – token by token, drawn from probabilities – and why fluent text can be false.

## Learning outcomes

    --{{0}}--
Learning outcomes.

- **U4.LO1** explain text generation as repeated next-token prediction from probabilities learned from text
- **U4.LO2** explain how temperature changes the sampling and the character of generated text
- **U4.LO3** explain hallucination as a structural consequence of generating plausible continuations

## A confident answer – and it is wrong

    --{{0}}--
A pupil asks a chatbot for the source of a quotation for her presentation.

A pupil asks a chatbot for the source of a quotation for her presentation. The chatbot gives an author, a book title and a page number. The text reads well. The book does not exist.

Was that a lie? A glitch? Or a predictable result of how the system produces text? By the end of this unit you will have built a tiny text generator that makes the same kind of error – and you will be able to explain why.

## Tokens and next-token probabilities

    --{{0}}--
A language model works with tokens: words, parts of words or punctuation marks.

- Text → **tokens** (words, word pieces, punctuation).
- Model: context → **probability for every next token** (Jurafsky & Martin, 2025).
- Writing = choose a token, append, repeat.
- n-gram: counting · LLM: transformer with billions of trained parameters (Vaswani et al., 2017).


    --{{1}}--
A language model computes probabilities for the next token from the context – and writes by repeating this step.

      {{1}}
> [!NOTE] Key message
> A language model computes probabilities for the next token from the context – and writes by repeating this step.

## Build your own next-token machine

    --{{0}}--
The model was "trained" on 12 true sentences about space. It only uses counts of which token followed which. Will all generated sentences be true? Will they all be copies of the training sentences?

**Predict:**

The model was "trained" on 12 true sentences about space. It only uses counts of which token followed which. Will all generated sentences be true? Will they all be copies of the training sentences?

    --{{1}}--
Press next token several times and watch the probability bars change with the context. Press 10 sentences. Count the copies and the new recombinations. Set the context length to 2 and 3 and generate again. Choose my own text and write 8–10 true sentences on a school topic of your choice; generate 10 sentences.

      {{1}}
****************************************

<iframe src="simulations/next-token.html?corpus=space&context=1" title="A tiny language model: next-token prediction" style="width:100%;height:680px;border:0;"></iframe>

**Observe:**

1. Press **next token** several times and watch the probability bars change with the context.
2. Press **10 sentences**. Count the copies and the new recombinations.
3. Set the context length to 2 and 3 and generate again.
4. Choose *my own text* and write 8–10 true sentences on a school topic of your choice; generate 10 sentences.

[Open in a new tab](simulations/next-token.html?corpus=space&context=1) · <small>If this does not load: Write 8 short true sentences on a sheet. Cut them into words. Start with "the" and always pick a word that followed the current word somewhere in your sentences. Check each new sentence: is it in your list? Is it true?</small>

****************************************

    --{{2}}--
Pick one new sentence that is false (e.g. "the earth orbits the moon"). Explain, step by step from the probability bars, how the model produced it. Why does a longer context produce more copies and fewer new sentences?

      {{2}}
****************************************

**Explain:**

Pick one new sentence that is false (e.g. "the earth orbits the moon"). Explain, step by step from the probability bars, how the model produced it. Why does a longer context produce more copies and fewer new sentences?

****************************************

## From probabilities to a choice: sampling and temperature

    --{{0}}--
The model delivers a probability distribution; a decoding procedure picks the actual token.

- **Greedy:** always the top token → predictable, repetitive.
- **Sampling:** random draw by probability → varied.
- **Temperature:** low = sharper · high = flatter.
- **Top-k / top-p:** draw only among the best candidates (Holtzman et al., 2020).

## Turn up the temperature

    --{{0}}--
At temperature 1, "homework" has the highest probability. What will happen to its probability at temperature 0.2 and at 3? How often will "taxes" be drawn in 200 draws at each temperature?

**Predict:**

At temperature 1, "homework" has the highest probability. What will happen to its probability at temperature 0.2 and at 3? How often will "taxes" be drawn in 200 draws at each temperature?

    --{{1}}--
Draw 200 words at temperatures 0.2, 1 and 3. Then set top-k to 2 and repeat at temperature 3. Switch to the capital city sentence: what do the probabilities of "Canberra" and "Sydney" mean for a factual question?

      {{1}}
****************************************

<iframe src="simulations/temperature.html?T=1&context=homework" title="Temperature: from scores to probabilities to a choice" style="width:100%;height:600px;border:0;"></iframe>

**Observe:**

Draw 200 words at temperatures 0.2, 1 and 3. Then set top-k to 2 and repeat at temperature 3. Switch to the *capital city* sentence: what do the probabilities of "Canberra" and "Sydney" mean for a factual question?

[Open in a new tab](simulations/temperature.html?T=1&context=homework) · <small>If this does not load: Write six words on cards and give each a number of tickets (e.g. 8, 4, 2, 1, 1, 1). Draw a ticket blindly 20 times. Then make the differences bigger (square the numbers) or smaller (all cards nearly equal) and draw again.</small>

****************************************

    --{{2}}--
Explain in your own words what temperature does to the distribution and why a factual answer can change between two identical questions.

      {{2}}
****************************************

**Explain:**

Explain in your own words what temperature does to the distribution and why a factual answer can change between two identical questions.

****************************************

## Transformer Explainer: a real language model in your browser

    --{{0}}--
Transformer Explainer runs a small real language model (GPT-2) in the browser and shows how it turns a text into probabilities for the next token, including a temperature slider . It connects your toy model with a real one.

**Why this resource:**

Transformer Explainer runs a small real language model (GPT-2) in the browser and shows how it turns a text into probabilities for the next token, including a temperature slider (Cho et al., 2024). It connects your toy model with a real one.

**[Open the website: Transformer Explainer: a real language model in your browser](https://poloclub.github.io/transformer-explainer/)**

    --{{1}}--
Enter a sentence beginning of your own. 1. Look at the list of next-token probabilities at the end of the pipeline. 2. Change the temperature and watch the distribution. 3. Generate several continuations. Note one similarity and one difference to your next-token machine.

      {{1}}
****************************************

**Your task:**

Enter a sentence beginning of your own. 1. Look at the list of next-token probabilities at the end of the pipeline. 2. Change the temperature and watch the distribution. 3. Generate several continuations. Note one similarity and one difference to your next-token machine.

<small>If this does not load: Use the next-token machine with context length 3 and your own text, and compare it with context length 1: describe how more context changes the probabilities.</small>

****************************************

## Plausible is not the same as true

    --{{0}}--
Your next-token machine produced sentences that read well and are false.

- Each token = a likely continuation of the **text**, not a checked fact.
- **Hallucination**: fluent but unsupported or false output (Ji et al., 2023).
- Structural, not a rare glitch – training rewards confident guessing (Kalai et al., 2025).
- Search/retrieval helps, but the answer is still generated.


    --{{1}}--
Language models generate plausible text; whether it is true must be checked outside the model.

      {{1}}
> [!NOTE] Key message
> Language models generate plausible text; whether it is true must be checked outside the model.

## The chatbot looks the answer up

    --{{0}}--
A chatbot answers by looking up the correct answer in a big database.

> **Common belief:** A chatbot answers by looking up the correct answer in a big database.

    --{{1}}--
A language model generates its answer token by token from probabilities computed by its parameters. There is no table of stored answers. Facts that appear frequently in the training text often come out correctly – rare facts, exact numbers and references are where errors are most likely. A useful test with pupils: ask a chatbot for the sources of a claim and check whether they exist.

      {{1}}
****************************************

**More accurate:**

A language model generates its answer token by token from probabilities computed by its parameters. There is no table of stored answers. Facts that appear frequently in the training text often come out correctly – rare facts, exact numbers and references are where errors are most likely.

A useful test with pupils: ask a chatbot for the sources of a claim and check whether they exist.



****************************************

## Reflection: Your own use of chatbots

    --{{0}}--
In which of your own uses of a chatbot would a fluent but false answer have mattered most? What would you check, and how, after this unit?

> In which of your own uses of a chatbot would a fluent but false answer have mattered most? What would you check, and how, after this unit?

## In your classroom: A next-token lesson for pupils

    --{{0}}--
The paper version of the next-token machine needs no computer and works from grade 7: Each group writes 8 true sentences about the current subject topic.

The paper version of the next-token machine needs no computer and works from grade 7:

1. Each group writes 8 true sentences about the current subject topic.
2. Cut into word cards; generate new sentences by the rule "pick a word that followed the current word".
3. Sort the results into *copied – new and true – new and false*.
4. Discussion: "What would a chatbot have to do to avoid the false ones?"

Pupils experience directly that fluent output is a by-product of the procedure – a stronger argument than any warning.

## Evidence task: Generator lab notebook

    --{{0}}--
Evidence task. Generator lab notebook.

Document your work with the next-token machine on your **own** training text (8–12 true sentences on a school topic):

**A. Mechanism** – one generated sentence explained token by token with screenshots of the probability bars.

**B. Temperature** – generated output at three temperatures (e.g. 0.2, 1, 2.5) and an explanation of the differences.

**C. Fluent but false** – one generated sentence that is fluent and false, with a mechanistic explanation of how it arose, and one rule for pupils' use of chatbots that follows from it.

**Output:**

One PDF or Markdown file (max. 2 pages) in your portfolio, file name `U4_<your name>`.

<small>Criteria: U4.K1, U4.K2, U4.K3</small>

## Summary

    --{{0}}--
A language model computes probabilities for the next token from the context and writes by repeating this step.

- A language model computes **probabilities for the next token** from the context and writes by repeating this step.
- **Sampling** and **temperature** decide which token is actually chosen – variation is built in.
- Fluent output is a likely continuation, **not a checked fact**: hallucination is structural.


    --{{1}}--
Plausible text is the product; truth has to be checked separately.

      {{1}}
> [!IMPORTANT] Key message
> Plausible text is the product; truth has to be checked separately.


## Sources

    --{{0}}--
Sources.

1. Jurafsky, D., & Martin, J. H. (2025). *Speech and language processing* (3rd ed., online draft). <https://web.stanford.edu/~jurafsky/slp3/>
2. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). Attention is all you need. *Advances in Neural Information Processing Systems, 30*. <https://arxiv.org/abs/1706.03762>
3. Holtzman, A., Buys, J., Du, L., Forbes, M., & Choi, Y. (2020). The curious case of neural text degeneration. *International Conference on Learning Representations (ICLR)*. <https://arxiv.org/abs/1904.09751>
4. Cho, A., Kim, G. C., Karpekov, A., Helbling, A., Wang, Z. J., Lee, S., Hoover, B., & Chau, D. H. (2024). *Transformer Explainer: Interactive learning of text-generative models* (arXiv:2408.04619). arXiv. <https://arxiv.org/abs/2408.04619>
5. Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys, 55*(12), Article 248. <https://doi.org/10.1145/3571730>
6. Kalai, A. T., Nachum, O., Vempala, S. S., & Zhang, E. (2025). *Why language models hallucinate* (arXiv:2509.04664). arXiv. <https://arxiv.org/abs/2509.04664>
7. Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? *Proceedings of FAccT '21*, 610–623. <https://doi.org/10.1145/3442188.3445922>

<small>Draft · core content not yet released (no QA record) · 2026-11-30</small>
