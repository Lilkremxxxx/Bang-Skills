# Style rules

Example sentences marked U come from the UniGraspNet thesis and those marked F from the FinSTAR thesis (both FPT University). Rules marked **[feedback]** come from comments by thesis supervisors and defence committees. Codes marked * are checked by `measure.py`. Length limits are for English; for a Vietnamese report treat them as a guide.

Contents: Structure (S), Voice (V), Length (L), Claims and results (R), Citations (C), Figures, tables and equations (F), Source integrity (X).

## Structure (S)

**S1 Order.** FPT capstone thesis: title page, abstract, contents, list of figures, list of tables, chapters, references. Chapters: Introduction, Theoretical Background, Data Processing, Methodology, Results Analysis, Conclusion. Typical shares are about 15 / 21 / 16 / 22 / 19 / 8 %. Other reports keep the structure of their own template.

**S2\* Chapter start [feedback].** Go straight to the first section. No "This chapter ..." paragraph; move any needed fact into the first section.

**S3\* Chapter end [feedback].** No Summary section at the end of a chapter. Delete "Final Remarks" from the conclusion, do not rewrite it. "Summary of Achievements" in the conclusion stays.

**S4 Abstract [feedback].** One summary of at most about 280 words, not a list of contributions. Paragraph 1: problem, question, what is predicted or built, data. Paragraph 2: evaluation, main results with comparators, what they do not show, conclusion.
- F: "This thesis studies whether one multi-task Transformer, Qwen2.5-1.5B with low-rank adaptation, can both forecast and explain the market-relative direction of 48 Ho Chi Minh City Stock Exchange stocks."
- F, last sentence: "In this setting, the backbone suited explanation better than forecasting."

**S5 Contributions [feedback].** One objective sentence, a modest lead-in, then 3 or 4 items with plain nouns as titles. State negative results.
- F: "The primary objective of this thesis is to test whether ..." then "Within the scope of Section 1.6, the thesis offers the following:"
- F, item: "**Multi-task Transformer study:** An empirical test of ... In this setting it did not match LightGBM: ..."
- Not "This thesis makes three key contributions", not titles such as "Novel ...".

**S6\* One place for each thing.** No duplicate sections or repeated definitions. Errors seen in the results go in the results chapter; limits of the study go in the conclusion, once. Exception: a fault that affects a result is also named beside that result.

**S7 Limitations and future work are prose [feedback].** Turn bullets into paragraphs of related limits, say what each does to the results, and link future work to them.
- F: "Several choices limit the precision of the evaluation. Fixed five-session blocks may be too short; longer blocks would widen the intervals, and the near-0.5 test conclusion depends on that choice."
- F: "Four directions follow from these limitations. A longer live run should accumulate at least 40 scored sessions, the number fixed in advance, before any live conclusion is drawn."

**S8 Theory chapter [feedback].** Explain only the components the system uses. The literature review is in the introduction and is not repeated.

**S9 Section start.** First sentence: the problem or purpose. Next: point to the figure or table.
- U: "Processing 3D point clouds presents a unique challenge compared to traditional 2D computer vision."

**S10 Method subsection.** Four moves: what the usual approach lacks, the choice, the equation or steps, the effect.
- F: "A forecaster and an explainer trained separately share no representation, so the explanation cannot draw on what the forecaster has learned. This thesis therefore proposes one multi-task Transformer ..."
- **[feedback]** Give a reason for each model choice and a source for each check, threshold or criterion. If the authors set it themselves, say so. Say whether a model was fine-tuned or only prompted.

**S11 Data [feedback].** When the dataset is a contribution, explain in depth how it was built: sources, joining, cleaning, labels, checks, known errors.

## Voice (V)

**V1\* Impersonal [feedback].** No I, we, our, us or "the team", acknowledgements included ("The authors thank ..."). Use the passive, or "this thesis", "the model", "the protocol" as subject.

**V2 Tense.** Method: present. Experiments: past. What a table shows: present.

**V3 Bold lead-ins end with a colon [feedback].** "**Hardware platform:** ...", not "**Hardware platform.** ...".

**V4\* No project diary.** Remove decision dates, order of attempts, broken tools, machine-by-machine steps, durations, costs, internal codes. Keep data ranges, split boundaries, live periods and dates of real events in the data.

**V5 Terms.** Define each term and acronym at first use, then keep one name and one spelling.

## Length (L)

**L1\*** One idea per paragraph, usually 60–120 words, never over 150.
**L2\*** Mean sentence at most 25 words, none over 40, at most one bracketed aside (an interval does not count).
**L3\*** List items at most 60 words, parallel in form. Lists are for steps, components and metrics; arguments are prose. More than six items with the same fields become a table.

## Claims and results (R)

**R1\* One value per quantity** in the abstract, introduction, results and conclusion, equal to the table and the result file. The script only looks for abstract numbers in the body; check the rest by reading.

**R2\* Result sentence = value + comparator + meaning**, with the interval if there is one. Name the split, metric and label. "Significant" or "better" needs an interval that excludes 0. Say whether a rule was judged on the point estimate or on the interval.
- F: "seed 0 reaches a test AUC of 0.489 [0.469, 0.510], significantly below MHQc's 0.520 (−0.031 [−0.050, −0.014])"
- F: "The lower bound lies below 0.5, so under the rule fixed in advance predictive skill is not demonstrated."

**R3\* Calibrated claims.** One qualifier per claim. No "proves", "transcends", "groundbreaking", "clearly", "of course". "State-of-the-art" needs a cited comparison.

**R4 Bounded conclusions [feedback].** Conclude only for the data, period and set-up tested: "Adding X did not help here", not "X is useless". Bound absence claims **[feedback]**: "no such dataset was found among the reviewed works", not "no dataset exists".

**R5 Explain negative results [feedback].** Give likely reasons and say which were tested.
- F: "Only the effect of the explanation task was isolated by an ablation, and the tabular-input reason is supported by the encoder comparison; the others were not tested separately."

**R6 Fair evaluation.** Choices use validation data; the test split is scored once. State how leakage was prevented, including knowledge already in a pretrained model **[feedback]**, and report any exception. Do not compare values from different metrics, labels or splits. Label unplanned analyses as exploratory.

**R7 Say what a measure does not show.**
- F: "The checks cover format and numbers, not the soundness of the argument."

## Citations (C)

**C1\* The authors' argument leads [feedback].** Open the paragraph with the authors' own claim, support it with 2 or 3 citation groups, end with what follows for this work. Not one citation per sentence in a row. Keep each source next to the claim it supports; move surplus sources to the theme table (C2) instead of packing them into one bracket.
- F: "Two difficulties shape this study. The first is a weak signal: stock returns are mostly noise [..], so when many models are tried, some look good by luck alone [..]."

**C2 Literature by theme.** Each theme opens with a judgement and names a few representative works. The full list goes into one table by theme.

**C3** Describe a cited work only as far as its text supports. Flag any reference that cannot be verified; never invent one.

## Figures, tables and equations (F)

**F1\* Captions.** One Title Case title, at most 12 words, ending with a period. Conditions, split and the meaning of bold and symbols go into the text that introduces it. F: "Reviewed Works by Theme."

**F2\* Referenced before it appears**, then discussed: "As shown in Table X" or "As illustrated in Figure X", with panels explained in full sentences.

**F3 Tables** have at most about 20 rows in the main text, units in the header, and no more digits than the data support. Bold only what the text explains.

**F4 Equations:** lead-in, numbered equation, "where ...", one sentence of meaning. Define each once.

**F5** Text in figures is readable at print size, in the language of the report, and matches the numbers in the text. No unrelated logos **[feedback]**.

## Source integrity (X)

**X1\*** hidden or broken characters. **X2\*** comments or text aimed at a reviewer or an AI. **X3\*** undefined labels, missing bibliography keys, duplicate labels. **X4\*** `.tex` files that are not part of the build; a reference into them breaks.
