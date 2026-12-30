# Statistics: what do your results really say?

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Working scientifically** (SC5-WS-05)

    - [Calculate descriptive statistics using SI units](#choose-the-right-average)

    **Working scientifically** (SC5-WS-06)

    - [Describe relationships between variables](#are-two-things-related)

    **Data science 2** (SC5-DA2-01)

    - [Outline how descriptive statistics help show patterns](#say-how-spread-out-the-results-are)
    - [Recognise the difference between causation and correlation](#are-two-things-related)

    Comparing two groups by how much they overlap goes a little further than Stage 5 asks.

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**Statistics helps you turn a list of results into an answer you can trust. You need three things: a typical value, how spread out the results are, and how many results you have.** This page is about the skills that you will use in most Year 9 and 10 investigations.

!!! info "Before you start"
    - You can calculate a **mean** and find an **outlier** (see [Processing](processing.md#averages-and-other-calculations)).
    - You know what **mean**, **median**, **mode** and **range** are (see [Data science](data-science.md#descriptive-statistics)).
    - You know why we do **repeat trials** (see [Performing](performing.md)).

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Workbook: Statistics"
    Make your own notes as you read. The [printable workbook (PDF)](../files/workbooks/statistics.pdf) has note scaffolds, practice questions at five levels, a self-check and answers.
<!-- /workbook-link -->

All the results on this page are made up for practice.

## Start with a sample

You can't test every battery in the world. You test a few, and use them to work out what the rest are like. Everything you want to know about is the **population**. The part that you test is the **sample**.

!!! tip "Picture it: lollies in a barrel"
    You want to know how many of the M&Ms in a big barrel are blue. One handful from the top might be mostly blue by luck. Several handfuls from **different places** in the barrel give you a much better idea. You need enough lollies, **and** you need them from all over the barrel.

A good sample is:

- **big enough**, so that one odd result doesn't change the answer much
- **random**, so that everything has a fair chance of being picked
- **not biased**, so that it doesn't leave out part of the population.

!!! misconception "Common mix-up"
    **Wrong idea:** A big sample is always a good sample.

    **Actually:** 1000 answers from people at a football game won't tell you Australia's favourite sport. A big sample from the wrong place is still wrong.

!!! tip "Try it: samples"
    Dig into the **[lolly barrel](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=sample){target="_blank" rel="noopener"}**, then see what happens to a survey with **[5, 50 and 500 people](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=sample&part=size){target="_blank" rel="noopener"}**.

## Look before you calculate

Draw a **dot plot** first: a number line with one dot for each result. These four sets of results all have a mean of 10, but they tell very different stories.

<figure markdown="span">
  ![Four dot plots with the same mean of 10. The first is bunched together, the second is spread out, the third has two separate bunches, and the fourth has one far outlier](../images/skills/statistics/same-mean.svg)
  <figcaption>Same mean, different data. The mean never tells the whole story.</figcaption>
</figure>

## Choose the right average

| If your results are… | Use the… | Because… |
| --- | --- | --- |
| Fairly even, with no outliers | **Mean** | It uses every result |
| Lopsided, or with a real outlier | **Median** | One extreme result hardly changes it |
| Words, not numbers, such as favourite colour | **Mode** | You can't add up colours |

**Example:** five students live 1, 2, 2, 3 and 42 km from school. The mean is 10 km, but four of the five live within 3 km. The median, 2 km, describes a typical student much better.

!!! tip "Try it: averages"
    **[Move the dots](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=average){target="_blank" rel="noopener"}** and watch the mean and median. Then practise **[choosing the right one](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=average&part=which){target="_blank" rel="noopener"}**.

## Say how spread out the results are

\[ \text{range} = \text{highest} - \text{lowest} \]

- A **small range** means that your trials agree with each other. The results are **reliable**.
- A **large range** means that the results changed a lot from trial to trial. Look for something that you didn't control.

A good results sentence has an average, a range and the number of trials: *"The ball bounced 62 cm on average (range 59 to 65 cm, 5 trials)."*

## Are two groups really different?

This is the most useful question in a school experiment. Two averages are almost **never** exactly the same, so "one is higher" isn't enough. Check whether the two groups **overlap**.

<figure markdown="span">
  ![Two pairs of dot plots. On the left, cups with and without a lid don't overlap. On the right, the bounce heights of two brands of ball overlap almost completely](../images/skills/statistics/overlap.svg)
  <figcaption>No overlap: a clear difference. Lots of overlap: you can't tell.</figcaption>
</figure>

| What you see | What you can say |
| --- | --- |
| **No overlap** between the groups | There is a clear difference |
| **A little overlap** | There may be a difference. Do more trials |
| **Lots of overlap** (each mean is inside the other group) | You can't tell. The difference could easily be luck |

!!! tip "Picture it: who is taller?"
    Pick five netballers and five jockeys. Every netballer will probably be taller than every jockey, so you don't need a big sample to see the difference. Now pick five people born in June and five born in July. One group will have a higher average, but it doesn't mean that June babies grow taller. It's just luck.

???+ example "Worked examples: comparing two groups"

    === "1. Follow: does a lid help?"

        Water temperature after 10 minutes (°C):

        | | Trial 1 | Trial 2 | Trial 3 | Trial 4 | Trial 5 |
        | --- | --- | --- | --- | --- | --- |
        | **No lid** | 58.2 | 57.5 | 59.1 | 58.0 | 58.7 |
        | **Lid** | 66.9 | 67.8 | 66.0 | 67.2 | 67.1 |

        **Step 1. Find each mean.** No lid: 291.5 ÷ 5 = **58.3 °C**. Lid: 335.0 ÷ 5 = **67.0 °C**.

        **Step 2. Find each range.** No lid: 57.5 to 59.1. Lid: 66.0 to 67.8.

        **Step 3. Do they overlap?** No. The coolest cup with a lid (66.0) is hotter than the hottest cup without one (59.1).

        **Step 4. Write a conclusion.** *"Water with a lid was 8.7 °C hotter on average after 10 minutes. The groups didn't overlap, so the results show a clear difference."*

    === "2. Less help: two brands of ball"

        Bounce height (cm). Brand A: 62, 65, 59, 64, 60. Brand B: 64, 61, 66, 60, 64.

        - **Means:** A is 62 cm and B is 63 cm.
        - **Ranges:** A is 59 to 65. B is 60 to 66.
        - **Overlap?** Yes, almost completely. Each mean is inside the other group.
        - **Conclusion:** *"Brand B bounced 1 cm higher on average, but the groups overlapped a lot. We can't tell if one brand is better."*

    === "3. Your turn: catapults"

        Distance (cm). Thin rubber band: 205, 212, 198, 220, 215. Thick rubber band: 296, 305, 288, 310, 301.

        **Step 1.** Find each mean.

        ??? success "Check step 1"
            Thin: 1050 ÷ 5 = **210 cm**. Thick: 1500 ÷ 5 = **300 cm**.

        **Step 2.** Find each range, and check for overlap.

        ??? success "Check step 2"
            Thin: 198 to 220. Thick: 288 to 310. There is **no overlap**.

        **Step 3.** Write a conclusion.

        ??? success "Check step 3"
            *"The thick band threw the ball 90 cm further on average. The groups didn't overlap, so there is a clear difference."*

!!! misconception "Common mix-up"
    **Wrong idea:** "We can't tell" means that the experiment failed.

    **Actually:** It is an honest result. It tells you that any difference is small compared with the spread of your trials. Say so, then suggest how to improve the experiment.

!!! tip "Try it: your investigation"
    Analyse an experiment **[with help](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=investigate&part=guided){target="_blank" rel="noopener"}**, then try **[one on your own](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=investigate&part=own){target="_blank" rel="noopener"}**. The results are different every time.

## Are two things related?

If you have **two numbers for each thing**, such as the height and arm span of each student, draw a **scatter graph**. Describe the **direction** (positive or negative) and the **strength** (strong or weak). See [Data science](data-science.md#univariate-and-bivariate-analysis) for pictures and examples.

Remember that a **correlation doesn't prove a cause**. Something else could be changing both.

## Which one do I use?

| My question | Calculate | Draw |
| --- | --- | --- |
| What is a typical result? | Mean or median | Dot plot |
| Are my trials reliable? | Range | Dot plot |
| Are two or more groups different? | Mean and range for each group, then check for overlap | Column graph of the means |
| Does one number change with another? | Mean for each value you tested | Scatter graph with a line of best fit |
| What fraction chose each option? | Percentages | Column graph |

!!! tip "Want to go further?"
    [Extension: statistics for bigger projects](statistics-extension.md) shows you standard deviation, error bars and how scientists test for luck. It is optional. It is good for a student research project, or if you plan to do senior science.

## Test yourself

These questions get harder as you go. Answer each one before you open the answer.

1. **Emerging.** Six trials gave 12, 15, 11, 14, 13 and 13 seconds. What is the range?

    ??? success "Answer 1"
        15 − 11 = **4 seconds**.

2. **Developing.** Find the mean of the results in question 1. Then write a sentence with the mean, range and number of trials.

    ??? success "Answer 2"
        78 ÷ 6 = **13 s**. *"The mean time was 13 s (range 11 to 15 s, 6 trials)."*

3. **Competent.** Seven houses have 1, 1, 2, 2, 3, 3 and 16 pets. Which average would you use, and why?

    ??? success "Answer 3"
        The **median**, 2 pets. The mean is 28 ÷ 7 = 4, because one house with 16 pets pulls it up. Six of the seven houses have fewer than 4.

4. **Proficient.** Plants with fertiliser grew 14, 19, 16, 21 and 15 cm. Plants without it grew 13, 17, 15, 18 and 12 cm. A student writes, "The fertiliser works, because the mean is 2 cm higher." Evaluate this conclusion.

    ??? success "Answer 4"
        The means are 17 cm and 15 cm. The groups are 14 to 21 and 12 to 18, so they overlap a lot, and each mean is inside the other group. The difference could be luck. A better conclusion is, *"The plants with fertiliser grew 2 cm more on average, but the groups overlapped, so we can't tell if it works. We should test more plants."*

5. **Mastery.** A company tests a study app. It asks people who have used it for a year if their marks went up. 90% of 2000 people say yes. Give two problems with this evidence, and design a better test.

    ??? success "Answer 5"
        **Problems:** people who didn't like the app probably stopped using it, so the sample is **biased**. There is **no comparison group**, and marks might go up anyway. People are also reporting on themselves. **Better test:** take a large group of students, put them into two groups at **random**, and give the app to only one group. Compare their real test marks before and after, and check for overlap.

## Key words

| Term | Meaning |
| --- | --- |
| Population | Everything that you want to know about. |
| Sample | The part of the population that you test. |
| Random | Chosen by chance, so that everything has the same chance of being picked. |
| Bias | Something that pushes your results in one direction, such as only asking your friends. |
| Dot plot | A number line with one dot for each result. |
| Overlap | When some results from one group are inside the range of another group. |
| Spread | How far apart the results are. The range is one way to measure it. |
