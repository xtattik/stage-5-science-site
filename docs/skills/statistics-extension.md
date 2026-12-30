# Extension: statistics for bigger projects

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    This page goes beyond the Stage 5 syllabus. It is there for longer projects and depth studies.

</div>
<!-- /syllabus-box -->

**Everything on this page is extension. You don't need it for Year 9 or 10 science.** It shows you the tools that scientists use to answer one big question: *could this result be luck?*

!!! info "Before you start"
    - You can compare two groups using their **means** and **overlap** (see [Statistics](statistics.md)).
    - You can type a formula into a **spreadsheet** (see [Processing](processing.md#calculating-a-mean-in-excel)).

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Extension workbook: Extension statistics"
    Make your own notes as you read. The [printable workbook (PDF)](../files/workbooks/statistics-extension.pdf) has note scaffolds, practice questions at five levels, a self-check and answers.
<!-- /workbook-link -->

!!! tip "When is it worth using?"
    Try one of these if you are doing a student research project, entering a science competition, or want a head start on senior science. **One** tool that you can explain is better than four that you can't.

You don't have to read it all. Pick what you need:

| I want to… | Go to |
| --- | --- |
| Describe the spread better than with a range | [Standard deviation](#standard-deviation-a-better-measure-of-spread) |
| Show how sure I am on a graph | [Error bars](#error-bars-how-sure-is-the-mean) |
| Find out if two groups are really different | [Could it be luck?](#could-it-be-luck-the-p-value) |
| Measure how strong a relationship is | [Correlation coefficient](#correlation-coefficient-how-strong-is-the-link) |
| Test counts, such as how many chose each option | [Chi-squared](#chi-squared-testing-counts) |

## Standard deviation: a better measure of spread

The range only uses two results: the highest and the lowest. The **standard deviation (SD)** uses all of them. It is roughly **how far a typical result is from the mean**.

*Think of it like this:* two buses are both on time **on average**. One is always within a minute. The other is often 8 minutes early or late. They have the same mean, but very different SDs. You'd catch the first one on exam day.

**In a spreadsheet:** `=STDEV.S(A2:A6)`

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/statistics/standard-deviation.jpg" aria-label="Animation: five results sit on a number line; each distance from the mean becomes a square, the squares add to 16, share out into four squares of area 4, and the side of one is 2 millimetres">
  <source src="../../videos/statistics/standard-deviation.mp4" type="video/mp4">
  <a href="../../videos/statistics/standard-deviation.mp4">Download the clip</a>
</video>

*Watch (40 s, no sound): the distances from the mean become squares, then one average square. It's the same five plants as the worked example below. Pause it whenever you like.*

**Why square them?** Some results are above the mean and some are below. If you just add the distances, they cancel out and you always get zero.

**Why divide by one less?** You worked out the mean from these same results, so they sit a little closer to it than to the true mean. Dividing by one less makes up for that.

???+ example "Worked example: SD by hand"

    Five plants grew 7, 12, 11, 11 and 9 mm in a week.

    **Step 1. Mean:** 50 ÷ 5 = **10 mm**

    **Step 2. How far is each result from the mean?** −3, 2, 1, 1, −1

    **Step 3. Square each one:** 9, 4, 1, 1, 1. They add to **16**.

    **Step 4. Divide by one less than the number of results:** 16 ÷ 4 = **4**

    **Step 5. Take the square root:** √4 = **2 mm**

    A typical plant grew about 2 mm more or less than the mean of 10 mm.

If your results make a bell shape, about **two thirds** are within 1 SD of the mean, and about **95%** are within 2 SDs.

<figure markdown="span">
  ![A bell curve. 68 per cent of results are within one standard deviation of the mean, 95 per cent are within two, and 99.7 per cent are within three](../images/skills/statistics/bell-curve.svg){ width="620" }
  <figcaption>Most results are close to the mean.</figcaption>
</figure>

🖥️ **Practise:** [build an SD step by step](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=sd&part=build){target="_blank" rel="noopener"}, then [see what it tells you](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=sd&part=read){target="_blank" rel="noopener"}.

## Error bars: how sure is the mean?

If you did your whole experiment again, you would get a slightly different mean. The **standard error (SE)** tells you how much the mean is likely to wobble.

\[ \text{SE} = \dfrac{\text{SD}}{\sqrt{\text{number of results}}} \]

More results make the SE smaller, so you can be more sure of the mean.

**Worked example:** the five plants above have an SD of 2 mm.

- \( \text{SE} = 2 \div \sqrt{5} = 0.9 \) mm

**Error bars** are lines drawn above and below each mean on a graph. They can show the SD, the SE or a **95% confidence interval** (a range that probably contains the true mean).

<figure markdown="span">
  ![The same two means drawn three times, with SD, 95 per cent confidence interval and SE error bars. The SD bars are the longest and the SE bars are the shortest](../images/skills/statistics/error-bar-types.svg)
  <figcaption>The same data (20 plants in each group), with three kinds of error bar.</figcaption>
</figure>

!!! misconception "Common mix-up"
    **Wrong idea:** Error bars show the mistakes that I made.

    **Actually:** They show natural spread, or how sure you are of the mean. Always write **which kind** you used under your graph.

🖥️ **Practise:** [watch means wobble](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=se&part=means){target="_blank" rel="noopener"}, then [read error bars on a graph](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=bars&part=read){target="_blank" rel="noopener"}.

## Could it be luck? The p-value

Checking for overlap is quick, but scientists want a number. The **p-value** answers this question:

> If there were **no real difference**, how often would luck give a gap at least this big?

- **A small p-value:** luck would hardly ever do this. There is probably a real difference.
- **A big p-value:** luck does this often. You can't tell.

Scientists usually draw the line at **0.05**, which is 1 time in 20. If \(p\) is less than 0.05, the result is called **statistically significant**.

!!! tip "Picture it: is your friend psychic?"
    A friend says that they can guess which hand holds a coin. They get one right. So what? Anyone would, half the time. If they get ten in a row right, luck would only do that about 1 time in 1000. Now you'd want to check for a trick! The p-value is that "1 time in 1000".

### Using a t-test

A **t-test** gives you the p-value for two groups of measurements. Let the spreadsheet do the work.

1. Put one group in column A and the other in column B.
2. Type `=T.TEST(A2:A6,B2:B6,2,3)`.
3. Compare the answer with 0.05.

(The 2 means "a difference in either direction". The 3 means "two separate groups". If you tested the **same** things before and after, change the 3 to a 1.)

**The examples from the [Statistics](statistics.md#are-two-groups-really-different) page:**

| Test | Difference between the means | p-value | What it means |
| --- | --- | --- | --- |
| Lid or no lid | 8.7 °C | less than 0.001 | Significant: luck almost never does this |
| Brand A or brand B | 1 cm | 0.54 | Not significant: luck does this about half the time |

**How to write it:** *"Water with a lid was 8.7 °C hotter after 10 minutes. This difference was significant (t-test, p < 0.001)."*

!!! misconception "Common mix-up"
    **Wrong idea:** "Not significant" means that there is no difference. "Significant" means that it is important.

    **Actually:** "Not significant" means **we can't tell yet**. "Significant" means **probably not luck**. A tiny difference that nobody cares about can still be significant if the sample is huge.

🖥️ **Practise:** [the cola test](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=luck&part=cola){target="_blank" rel="noopener"}, [the shuffle test](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=luck&part=shuffle){target="_blank" rel="noopener"}, then [t-tests](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=ttest){target="_blank" rel="noopener"}.

## Correlation coefficient: how strong is the link?

A scatter graph shows you if two things are related. The **correlation coefficient**, \(r\), gives the strength a number from −1 to 1.

<figure markdown="span">
  ![Four scatter graphs. r of 0.99 is very strong, r of 0.60 is moderate, r of 0 has no pattern, and a curved pattern also has r of 0](../images/skills/statistics/r-values.svg)
  <figcaption>r only measures straight-line patterns. Always look at the graph.</figcaption>
</figure>

| \(r\) | Meaning |
| --- | --- |
| Close to 1 | Strong positive: both go up together |
| Close to 0 | No straight-line pattern |
| Close to −1 | Strong negative: one goes up as the other goes down |

**In a spreadsheet:** `=CORREL(A2:A11,B2:B11)`

Be careful with small samples. With only 5 points, luck can easily give you \(r = 0.7\). And even \(r = 0.99\) doesn't prove that one thing **causes** the other.

🖥️ **Practise:** [guess r](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=corr&part=guess){target="_blank" rel="noopener"}, then [find the real cause](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=corr&part=cause){target="_blank" rel="noopener"}.

## Chi-squared: testing counts

Sometimes you don't measure, you **count**: how many slaters chose the damp side, or how many people picked each drink. For counts, use **chi-squared** (say "ky squared", written \(\chi^2\)). It compares what you **observed** with what you'd **expect** from luck.

???+ example "Worked example: do slaters like damp places?"

    You test 40 slaters, one at a time. **29** choose the damp side and **11** choose the dry side.

    **Step 1. What would you expect if they didn't care?** Half each: 20 and 20.

    **Step 2. For each side: (observed − expected)² ÷ expected**

    - Damp: \(9^2 \div 20 = 4.05\)
    - Dry: \((-9)^2 \div 20 = 4.05\)

    **Step 3. Add them:** \(\chi^2 = 8.10\)

    **Step 4. Compare with the limit.** For two choices, the limit is **3.84**. Our number is bigger, so the result is significant. Luck alone would hardly ever do this.

    *"More slaters chose the damp side (29 of 40). This was significant (χ² = 8.10, p < 0.01)."*

| Number of choices | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- |
| Limit for \(\chi^2\) | 3.84 | 5.99 | 7.81 | 9.49 | 11.07 |

Use the real counts, not percentages, and make sure that you **expect** at least 5 in each group.

🖥️ **Practise:** [see how chi-squared works](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=chi&part=idea){target="_blank" rel="noopener"}, then [try one with help](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=chi&part=guided){target="_blank" rel="noopener"}.

## Which test do I need?

| What I have | Tool |
| --- | --- |
| Measurements in **two groups** | t-test |
| **Two measurements** for each thing | Correlation coefficient |
| **Counts** in categories | Chi-squared |

🖥️ **Practise:** [choose the right test](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=which&part=practice){target="_blank" rel="noopener"}, then do a [full analysis with help](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=full&part=guided){target="_blank" rel="noopener"}.

## Try these

1. Group A's results have an SD of 0.2 s, and group B's have an SD of 1.5 s. The means are the same. Whose results are more reliable?

    ??? success "Answer"
        Group A's. Their results are much closer together.

2. A t-test on two brands of paper towel gives \(p = 0.30\). A friend writes, "This proves that the brands are the same." Fix the sentence.

    ??? success "Answer"
        *"There was no significant difference between the brands (p = 0.30)."* You can't prove that they are the same. A bigger sample might show a small difference.

3. A coin is flipped 100 times and lands on heads 58 times. Is it an unfair coin? Use chi-squared.

    ??? success "Answer"
        Expect 50 and 50. \(\chi^2 = 8^2 \div 50 + (-8)^2 \div 50 = 1.28 + 1.28 = 2.56\). That is less than 3.84, so it isn't significant. A fair coin could easily do this.

4. A student tests 20 different foods to see if they improve memory. One gives \(p = 0.04\). Should they get excited?

    ??? success "Answer"
        Not yet. Luck gives \(p < 0.05\) about 1 time in 20, and they did 20 tests. They should test that food again with new people.

## Going even further

The Stage 6 site has a full set of [statistics pages for senior investigations](https://senior-science-website.pages.dev/resources/statistics/){target="_blank" rel="noopener"}. It includes a [calculator](https://senior-science-website.pages.dev/resources/statistics/spreadsheets/#the-statistics-calculator){target="_blank" rel="noopener"} that you can paste your own results into. It is written for Years 11 and 12, so expect it to be harder.

## Key words

| Term | Meaning |
| --- | --- |
| Standard deviation (SD) | Roughly how far a typical result is from the mean. |
| Standard error (SE) | How much a mean is likely to change if you repeat the whole experiment. |
| Error bar | A line on a graph that shows the spread of the results, or how sure you are of the mean. |
| 95% confidence interval | A range that probably contains the true mean. |
| p-value | How often luck alone would give a result at least as extreme as yours, if nothing were really going on. |
| Statistically significant | Unlikely to be luck. The p-value is less than 0.05. |
| t-test | A test that compares the means of two groups. |
| Correlation coefficient (r) | A number from −1 to 1 that shows how close the points are to a straight line. |
| Chi-squared (χ²) | A test that compares counts with what you would expect from luck. |
