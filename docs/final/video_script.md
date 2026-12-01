# Demo video script (P7, draft)

Target length: 8 to 10 minutes. **The Streamlit app is the main focus (about 5 minutes on screen). There are 4 slides.** The narration is about 850 words (about 6 minutes), plus about 2 minutes of typing and waiting in the demos, so about 8 to 9 minutes in total. If it comes in under 8, go slower through the result page.

Numbers come from `final_conclusions.md` (A1 to A3, part B), `final_system_section.md` and the report.

**The 4 slides** (built deck: https://claude.ai/artifact/ETk2wctoWujMBcRKmxoBEd; the speaker notes on each slide hold its lines)

| # | Slide | Content |
|---|---|---|
| 1 | Title and problem | Title, three names, and the three scores (capacity, willingness, behavior) with "final band = lowest of the three" |
| 2 | Results against the baseline | `figures/final_error_vs_cost.png`, the test setup, and avg error for the fixed form A vs CWF |
| 3 | What we learned | Left: three controlled comparisons. Right: three failures (false facts, stop rule, one LLM losing track) |
| 4 | Trade-offs, limitations, next | Three short lists |

**Where the brief's topics are covered**

| Brief asks for | Part |
|---|---|
| System design | App demo 1 (explained live on the app) |
| Baseline | Slide 2 (fixed form A; one LLM running everything, D0) |
| Evaluation | Slide 2, app demo 2 (classmate study) |
| Experiments and comparisons | Slides 2 and 3 |
| Failure analysis | Slide 3 |
| Trade-offs | App demo 2, slide 4 |
| Lessons learned | Slide 3 |
| Limitations and future direction | Slide 4 |

**Speakers** (agree this with Siya and Somaditya first):
- **Preyansh:** drives the screen in both demos and speaks only the short demo lines in part 2 (about 65 words, under 30 seconds).
- **Siya:** parts 1 and 2 (the design explanation during the demo) and 3.
- **Somaditya:** parts 4, 5 and 6.

**If the video runs long,** cut the "other failures" line in part 5 (−15 s) and the classmate-study paragraph in part 3 (−20 s).

**Before recording**
- Open two tabs:
  - `https://2sigmoid.streamlit.app/?demo=CWF`
  - `https://2sigmoid.streamlit.app/` (the study app)
- For the study session, use the spare code **P99**, not a real participant's code. Tell Somaditya to leave P99 out of the study data.
- Enter the access code off screen.
- Keep the Streamlit settings page closed. It shows the API keys.
- Do one practice run of each demo. The AI questions change every run.

---

## 1. Slide 1: the problem (0:00 to 0:45)

*Speaker: Siya*

> Beginner investors are usually asked one thing: how much risk do you like? But what people say often differs from what they can afford, and from what they actually do when the market drops.
>
> So our app estimates three separate scores, from 0 to 1: **capacity**, how much loss you can afford; **willingness**, the risk you say you like; and **behavior**, what you do in a loss. Each has a band from 1 to 5, and the final band is the lowest of the three. A bold talker with no savings is not told to take big risks.
>
> Let's see it live.

## 2. App demo 1: the facts-first interviewer, CWF (0:45 to 4:00)

*Speakers: Preyansh (drives the screen, short lines in italics below), Siya (design explanation)*

**[Screen: the `?demo=CWF` tab. Click Start the demo.]**

**Preyansh:** *"This is our final method, CWF. First come five questions about my finances."*

**[Answer the first form question.]**

**Siya:**
> Behind the app, a **belief engine in plain code** keeps a probability distribution for every score and money fact. Before each question it picks the one expected to tell us most about the final band. So the order of these questions changes from person to person.
>
> The money facts are on a form on purpose. People often mis-state facts out loud, and in our tests a form gave clearly lower capacity error.

**[Answer the other 4 form questions.]**

**Preyansh:** *"Now it switches to a conversation."*

**[First conversation question appears.]**

**Siya:**
> For willingness and behavior, the engine still chooses *what* to ask, and the language model only writes the question naturally from the conversation so far. When I answer, a second AI step, the extractor, turns my words into evidence: a score, whether it's a past action or just a feeling, and whether it's clear or vague. A vague answer can be asked again.
>
> In Milestone 2 one language model ran the whole interview, and it got worse the longer it talked. Splitting the work this way, with code deciding and the model only reading and writing, fixed that.

**[Answer the 5 conversation questions. Suggested answers:]**
1. "I'm fine with some ups and downs if it pays off over the long run."
2. "In 2022 my stocks fell about 20 percent and I panicked and sold most of them."
3. Answer the rest naturally. Ranges are fine.

**[Screen: the result page. Point at each part.]**

**Preyansh:** *"Here are my three scores and the final band, the lowest of the three. The bar shows how sure it is. And it flagged a mismatch: I say I'm fine with risk, but I sold in a loss. This is a research profile, not investment advice."*

## 3. App demo 2: the AI interviewer and the classmate study (4:00 to 5:15)

*Speakers: Preyansh drives the screen silently; Siya speaks*

**[Screen: the study tab. Log in as P99. P99 is odd, so part 1 is the standard form. Skip it in the edit and show part 2, the adaptive interviewer (D).]**

> This is the same app our 21 classmates used. Each did a standard form and this AI interviewer, called D. Unlike CWF, D hears the money facts in conversation.

**[Early: "I have about six months of expenses saved."
Later: "Honestly, I have almost no savings."]**

> Watch: I've just contradicted myself about savings. It notices and asks a neutral follow-up instead of guessing.

**[Screen: point at the follow-up question in the chat.]**

> D flags 86 to 92 percent of planted contradictions. CWF can't, because like any form it takes the ticked fact as given. That's a trade-off we chose.
>
> With the classmates, the form and this interviewer gave the same band for 14 of 21 people, and the rest were one band apart.

**Note:** in study mode the result page doesn't list flags, so the follow-up question is the visible sign.

## 4. Slide 2: results against the baseline (5:15 to 6:30)

*Speaker: Somaditya*

> To measure accuracy we needed true profiles, so we built 99 AI test users with known profiles and realistic noise, including false money facts said out loud. We ran 13 methods at 5, 10 and 15 questions, three times each: about 17,000 interviews.
>
> Our baseline is what most platforms use: a **fixed questionnaire**, the same short list for everyone. CWF has the lowest average error of all 13 methods at every budget: 0.118, 0.085 and 0.082. Against the fixed form it is clearly better at 10 questions, with 0.029 lower error and 19 points more exact bands. At 5 and 15 the difference is not clear.
>
> Our Milestone 2 design, one LLM running everything, went from 0.128 error at 5 questions to 0.161 at 15. CWF costs about one cent per interview.

## 5. Slide 3: what we learned (6:30 to 7:45)

*Speaker: Somaditya*

> We ran controlled comparisons that change one thing at a time. The biggest single gain was not AI. It was a rule: **ask the money facts first**. A plain form can use it for free, and that is our no-AI alternative, CF. With everything else equal, talking about attitudes ties the form overall. It helps people who answer clearly, by about 0.02.
>
> Our main failures:
> - The AI interviewer's capacity errors came from false facts, not bad reading. On clean turns the extractor held the true value 97 percent of the time, and on false-fact turns 0 to 10 percent.
> - The stop rule promised the band would change under 5 percent of the time after it stopped. It changed 7 to 14 percent. Requiring 80 percent certainty brought it to 0 to 3.
> - Other failures: the question writer restated earlier answers in 12.4 percent of questions. Version 2 brought that to 0.
>
> The lesson: let code keep the evidence, and test the boring alternative.

## 6. Slide 4: trade-offs, limitations, next (7:45 to 8:45)

*Speaker: Somaditya*

> **Trade-offs.** Facts on a form are more accurate, but only a conversation can catch a false one. CWF costs about one cent and one second per question, while CF is free and ten times faster, with nearly the same error.
>
> **Limitations.** The main results come from AI test users. The classmate study is small and tested D, not CWF. We never compared a band with what someone did later.
>
> **Next:** a longer study against real behavior; money-fact questions with a tick box plus a short written answer, to catch mis-ticks; test users from more models; and the portfolio step we dropped.
>
> Thanks for watching.

---

**Before submitting, check that the video shows** (`plan.md`, P7):
- [ ] one CWF session and one study session (A or D)
- [ ] the final band and the three scores
- [ ] a contradiction (D's follow-up question) and the mismatch flag (CWF)
- [ ] the line "not investment advice"
- [ ] length between 8 and 10 minutes
