# Demo video script (P7)

This script uses ASD-STE100 Simplified Technical English. The sentences are short, each step has one instruction, the voice is active, and there are no contractions. CWF, CF, D, D0, belief engine and extractor are technical names from the report.

## General information

- Length of the video: 8 to 10 minutes.
- Main item: the Streamlit app. The app is on the screen for approximately 5 minutes.
- Number of slides: 4.
- Narration: approximately 850 words (approximately 6 minutes).
- Typing and waiting in the demos: approximately 2 minutes.
- Data sources: `final_conclusions.md` (A1 to A3, part B), `final_system_section.md` and the report.

NOTE: If the video is shorter than 8 minutes, speak more slowly on the result page.

**The 4 slides** (deck: https://claude.ai/artifact/ETk2wctoWujMBcRKmxoBEd. The speaker notes on each slide contain the text for that slide.)

| # | Slide | Content |
|---|---|---|
| 1 | Title and problem | The title, the three names, and the three scores (capacity, willingness, behavior). The final band is the lowest of the three. |
| 2 | Results against the baseline | `figures/final_error_vs_cost.png`, the test setup, and the average error of the fixed form A and of CWF |
| 3 | What we learned | Left: three controlled comparisons. Right: three failures (false facts, stop rule, one LLM for all of the interview) |
| 4 | Trade-offs, limitations, next steps | Three short lists |

**Topics from the brief**

| Topic | Part |
|---|---|
| System design | Part 2 (the app explains the design) |
| Baseline | Part 4 (fixed form A, and D0: one LLM for all of the interview) |
| Evaluation | Part 3 (classmate study) and part 4 |
| Experiments and comparisons | Parts 4 and 5 |
| Failure analysis | Part 5 |
| Trade-offs | Parts 3 and 6 |
| Lessons learned | Part 5 |
| Limitations and future direction | Part 6 |

**Speakers**

- Preyansh: operates the screen in the two demos. Preyansh speaks only the short lines in part 2 (approximately 65 words, less than 30 seconds).
- Siya: speaks parts 1 and 3, and the design text in part 2.
- Somaditya: speaks parts 4, 5 and 6.

NOTE: Get the agreement of Siya and Somaditya before you record.

**If the video is too long**

1. Remove the "Other failure" line in part 5. This removes approximately 15 seconds.
2. Remove the classmate-study paragraph in part 3. This removes approximately 20 seconds.

## Before you record

1. Open this tab: `https://2sigmoid.streamlit.app/?demo=CWF`.
2. Open this tab: `https://2sigmoid.streamlit.app/` (the study app).
3. Use the spare code P99 for the study session. Do not use the code of a real participant.
4. Tell Somaditya to remove P99 from the study data.
5. Stop the screen recording before you type the access code.
6. Start the screen recording again after you type the access code.
7. Do one practice run of each demo. The AI questions change at each run.

CAUTION: DO NOT OPEN THE STREAMLIT SETTINGS PAGE DURING THE RECORDING. THE PAGE SHOWS THE API KEYS.

---

## 1. Slide 1: the problem (0:00 to 0:45)

*Speaker: Siya*

> Platforms usually ask beginner investors one question: "How much risk do you like?" But what people say is often different from the loss that they can accept. It is also often different from what they do when the market falls.
>
> Thus, our app calculates three separate scores from 0 to 1. **Capacity** is the loss that you can accept. The app calculates it from five money facts. **Willingness** is the risk that you say that you like. **Behavior** is what you do when you have a loss.
>
> Each score has a band from 1 to 5. The final band is the lowest of the three bands. Thus, the app does not tell a bold speaker with no savings to take large risks.
>
> Now we show the app.

## 2. App demo 1: the facts-first interviewer, CWF (0:45 to 4:00)

*Speakers: Preyansh (operates the screen and speaks the short lines), Siya (speaks the design text)*

1. Show the `?demo=CWF` tab.
2. Click **Start the demo**.
3. Preyansh says: *"This is our final method, CWF. First, the app asks five questions about my money."*
4. Answer the first form question.
5. Siya says:

   > The app uses a belief engine. The belief engine is plain code. For each score and each money fact, it keeps a probability distribution. Before each question, the engine selects the question that gives the most information about the final band. Thus, the order of these questions is different for each person.
   >
   > The money facts are on a form for a reason. People often give incorrect facts in a conversation. In our tests, a form gave a clearly lower capacity error.

6. Answer the other four form questions.
7. Preyansh says: *"Now the app changes to a conversation."*
8. Wait for the first conversation question.
9. Siya says:

   > For willingness and behavior, the engine selects the topic of each question. The language model only writes the question from the words of the conversation.
   >
   > When I answer, a second AI step reads my words. We call this step the extractor. The extractor changes my words into evidence. The evidence has three parts: a score, the type of answer, and how clear the answer is. The type is a past action or a statement about what I like. If an answer is not clear, the engine can ask the question again.
   >
   > In Milestone 2, one language model did all of the interview. Its error increased with each new question. Now the code makes all of the decisions, and the model only reads and writes text. This change corrected the problem.

10. Type these two answers to the first two conversation questions:
    - "I'm fine with some ups and downs if it pays off over the long run."
    - "In 2022 my stocks fell about 20 percent and I panicked and sold most of them."
11. Type the other answers in your own words. You can give ranges.

    NOTE: The two answers in step 10 are examples of natural speech. They are not in STE because the extractor must read natural speech.

12. Show the result page.
13. Point to each part of the result page.
14. Preyansh says: *"These are my three scores and the final band. The final band is the lowest of the three. The bar shows how sure the app is. The app also found a mismatch. I say that I like risk, but I sold in a loss. This is a research profile. It is not investment advice."*

## 3. App demo 2: the AI interviewer and the classmate study (4:00 to 5:15)

*Speakers: Preyansh (operates the screen and does not speak), Siya (speaks)*

1. Show the study tab.
2. Enter the code P99.
3. Do part 1, the standard form. P99 is an odd code, thus part 1 is the standard form.
4. Remove part 1 from the video when you edit the video.
5. Start part 2, the adaptive interviewer (D).
6. Siya says:

   > This is the same app that our 21 classmates used. Each classmate did a standard form and this AI interviewer. We call the AI interviewer D. D is different from CWF because D gets the money facts from the conversation.

7. Early in part 2, type: "I have about six months of expenses saved."
8. Later in part 2, type: "Honestly, I have almost no savings."
9. Siya says:

   > Look: I gave two different answers about my savings. The app finds the contradiction. It asks a neutral question again. It does not guess.

10. Point to the new question in the chat.
11. Siya says:

    > D finds 86 to 92 percent of the contradictions that we added in the tests. CWF cannot do this. Like all forms, CWF accepts the selected fact as correct. We chose this trade-off.
    >
    > With the classmates, the form and D gave the same band for 14 of 21 people. For the other people, the two bands had a difference of one.

NOTE: In study mode, the result page does not show the flags. The new question in the chat is the visible sign of the contradiction.

## 4. Slide 2: results against the baseline (5:15 to 6:30)

*Speaker: Somaditya*

> To measure accuracy, we must know the true profile of each person. Thus, we made 99 AI test users with known profiles. The test users also make realistic errors. Some of these errors are false money facts in the conversation. We used 13 methods at 5, 10 and 15 questions, and we did each run three times. In total, we did approximately 17,000 interviews.
>
> Our baseline is the method that most platforms use. It is a fixed questionnaire with the same short list for each person. CWF has the lowest average error of the 13 methods at each budget. The errors are 0.118, 0.085 and 0.082.
>
> At 10 questions, CWF is clearly better than the fixed form. Its error is 0.029 lower, and its band is exactly correct 19 points more often. At 5 and 15 questions, the difference is not clear.
>
> In Milestone 2, one LLM did all of the interview. Its error increased from 0.128 at 5 questions to 0.161 at 15 questions. One CWF interview costs approximately one cent.

## 5. Slide 3: what we learned (6:30 to 7:45)

*Speaker: Somaditya*

> We did controlled comparisons. Each comparison changes only one item. The largest gain did not come from AI. It came from a rule: **ask the money facts first**. A plain form can use this rule at no cost. This form is our alternative without AI, and we call it CF.
>
> When all other items are equal, a conversation about attitudes gives the same result as a form. It helps people who answer clearly. For these people, the error decreases by approximately 0.02.
>
> These are our main failures:
> - The capacity errors of the AI interviewer came from false facts, not from errors of the extractor. On clean turns, the extractor kept the true value 97 percent of the time. On turns with a false fact, it kept the true value 0 to 10 percent of the time.
> - After the stop, the band must change in less than 5 percent of runs. The real value was 7 to 14 percent. Now the engine must also be 80 percent sure before it stops. This change decreased the value to 0 to 3 percent.
> - Other failure: the question writer repeated earlier answers in 12.4 percent of questions. Version 2 decreased this value to 0.
>
> The lesson is: let the code keep the evidence. Also, always test the simple alternative.

## 6. Slide 4: trade-offs, limitations, next steps (7:45 to 8:45)

*Speaker: Somaditya*

> **Trade-offs.** A form gives more accurate money facts. But only a conversation can find a false fact. One CWF interview costs approximately one cent, and each CWF question takes approximately one second. CF costs nothing and is ten times faster, and its error is almost the same.
>
> **Limitations.** The main results come from AI test users. The classmate study is small, and it tested D, not CWF. We did not compare a band with what a person did later.
>
> **Next steps:**
> - Do a longer study, and compare the bands with real behavior.
> - Ask each money fact with a tick box and a short written answer. This can find incorrect ticks.
> - Use test users from more models.
> - Add the portfolio step that we removed.
>
> Thank you.

---

## Before you submit

Make sure that the video shows these items (`plan.md`, P7):

- [ ] One CWF session and one study session (A or D)
- [ ] The final band and the three scores
- [ ] A contradiction (the new question from D) and the mismatch flag (CWF)
- [ ] The sentence "This is a research profile. It is not investment advice."
- [ ] A length of 8 to 10 minutes
