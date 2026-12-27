---
title: Extension statistics
outcome: Beyond Stage 5
extension: Standard deviation, error bars, p-values, correlation and chi-squared, for big projects and senior science. You don't need any of this for Year 9 or 10 Science.
pages:
  - skills/statistics-extension.md
---
# Notes: skills/statistics-extension.md

## Pick what you need

You don't have to do all of this workbook. Tick the tool that fits your project, then do that part.

| My data is… | Tool | I need it |
| --- | --- | --- |
| Measurements in two groups | [[t-test]] | |
| Two numbers for each thing | [[correlation (r)]] | |
| Counts in categories | [[chi-squared]] | |

## Standard deviation

The standard deviation (SD) is roughly how far a [[typical]] result is from the [[mean]]. It's better than the range because it uses [[all]] of the results.

In a spreadsheet: [[=STDEV.S(A2:A6)]]

A small SD means…

{1}

A: The results are close together (near the mean).

## Try it: SD by hand

Five results: **18, 18, 20, 22, 22**. The mean is 100 ÷ 5 = **20**.

| Result | Distance from the mean | Distance squared |
| --- | --- | --- |
| 18 | [[−2]] | [[4]] |
| 18 | [[−2]] | [[4]] |
| 20 | [[0]] | [[0]] |
| 22 | [[2]] | [[4]] |
| 22 | [[2]] | [[4]] |

Add the squares: [[16]]

Divide by one less than the number of results: 16 ÷ 4 = [[4]]

Take the square root. SD = [[2]]

## The bell curve

A set of plants has a mean height of 30 cm and an SD of 4 cm. The lines are at the mean, 1 SD and 2 SDs. Write the heights in the boxes.

{label bell 115}

About [[68]]% of the plants are within 1 SD of the mean. About [[95]]% are within 2 SDs.

A: The boxes are 22, 26, 30, 34 and 38 cm.

## Standard error

If I repeat the whole experiment, I get a slightly different mean. The standard error (SE) says how much the [[mean]] is likely to change.

SE = SD ÷ √(number of results)

An SD is 6 cm. Find the SE for 9 results [[2 cm]] and for 36 results [[1 cm]].

To make the SE smaller, I can…

{1}

A: 6 ÷ √9 = 6 ÷ 3 = 2 cm. 6 ÷ √36 = 6 ÷ 6 = 1 cm. Collect more results.

## Error bars

Error bars can show the [[SD]], the [[SE]] or a 95% [[confidence interval]]. I must always say [[which one]] I used.

These error bars show 95% confidence intervals.

{label error-bars 135}

| | Do the bars overlap? | What can I say? |
| --- | --- | --- |
| Graph 1 | | |
| Graph 2 | | |

A: Graph 1: no, so there is probably a real difference. Graph 2: yes, so you can't tell from the graph. Do a t-test to check.

## The p-value

A p-value answers this question. If there were no real [[difference]], how often would [[luck]] give a gap at least this big?

| p-value | What it means | What I write |
| --- | --- | --- |
| Less than 0.05 | [[probably not luck]] | [[significant]] |
| 0.05 or more | [[I can't tell]] | [[not significant]] |

"Not significant" doesn't mean "no difference" because…

{2}

A: There may be a small difference that your experiment couldn't show. A bigger sample might find it.

## Doing a t-test

A t-test compares the means of two groups. In a spreadsheet:

=T.TEST(A2:A6, B2:B6, 2, 3)

The **2** means [[a difference in either direction]]. The **3** means [[two separate groups]]. If I test the same things before and after, I change the 3 to a [[1]].

A sentence that reports a result:

{2}

A: For example: *Water with a lid was 8.7 °C hotter after 10 minutes. This difference was significant (t-test, p < 0.001).*

## Correlation coefficient

The correlation coefficient, r, goes from [[−1]] to [[1]].

| r | What it means |
| --- | --- |
| 0.95 | [[strong positive]] |
| 0.1 | [[almost no pattern]] |
| −0.9 | [[strong negative]] |

In a spreadsheet: [[=CORREL(A2:A11,B2:B11)]]

I always look at the graph too, because…

{2}

A: r only measures straight-line patterns. A clear curve can have an r near 0, and one outlier can change r a lot.

## Chi-squared

I use chi-squared when I [[count]] things in categories.

For each category: (observed − expected)² ÷ [[expected]]. Then I [[add]] them up, and compare the total with the limit.

| Number of choices | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- |
| Limit | 3.84 | 5.99 | 7.81 | 9.49 | 11.07 |

If my total is **bigger** than the limit, the result is [[significant]].

**Try it.** 50 slaters choose a side. 34 choose the dark side and 16 choose the light side. Luck would give 25 and 25.

{4}

A: Dark: 9² ÷ 25 = 3.24. Light: (−9)² ÷ 25 = 3.24. Total: 6.48. This is bigger than 3.84, so it's significant. The slaters prefer the dark side.

# Investigation: Can people pick a random number?

**Aim:** To use chi-squared to find out if people choose numbers at random.

**Method**

1. Ask at least 20 people, one at a time, "Quickly, pick a number from 1 to 4." Don't let them hear each other.
2. Tally the answers.
3. If people really chose at random, each number would get about the same count. This is the **expected** count: the total ÷ 4.

| Number | Sample: observed | Sample: expected | (O − E)² ÷ E | Mine: observed | Mine: expected | (O − E)² ÷ E |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5 | 10 | [[2.5]] | [[ ]] | [[ ]] | [[ ]] |
| 2 | 9 | 10 | [[0.1]] | [[ ]] | [[ ]] | [[ ]] |
| 3 | 19 | 10 | [[8.1]] | [[ ]] | [[ ]] | [[ ]] |
| 4 | 7 | 10 | [[0.9]] | [[ ]] | [[ ]] | [[ ]] |

### Analysis

1. Add the sample's last column to find chi-squared. Compare it with the limit for four choices.
{3}
2. Write a conclusion for the sample.
{3}
3. Work out chi-squared for your own data, and write a conclusion.
{5}
4. Why must people not hear each other's answers?
{2}

A: 1. 2.5 + 0.1 + 8.1 + 0.9 = 11.6. The limit is 7.81, so it's significant.
2. For example: *People didn't choose the numbers equally (χ² = 11.6, p < 0.05). They chose 3 most often (19 of 40).*
3. Your answer depends on your data. Use the same steps, and make sure that you expect at least 5 for each number.
4. They might copy or avoid someone else's number. Then the answers aren't separate from each other.

# Practice

## Emerging

1. Two runners have the same mean time. Runner A has an SD of 0.1 s, and runner B has an SD of 0.9 s. Who is more consistent? [[ ]]
A: Runner A.
2. Is p = 0.03 significant? [[ ]] Is p = 0.4 significant? [[ ]]
A: Yes, no.
3. Which r value shows the strongest link: 0.3, −0.95 or 0.7? [[ ]]
A: −0.95. The minus sign only shows the direction.

## Developing

4. Find the SD of 47, 47, 50, 53 and 53.
{5}
A: Mean: 250 ÷ 5 = 50. Distances: −3, −3, 0, 3, 3. Squares: 9, 9, 0, 9, 9, which add to 36. 36 ÷ 4 = 9. SD = √9 = 3.
5. Choose *t-test*, *correlation* or *chi-squared*. Do taller people have longer arms? [[ ]] Do more people choose tea or coffee? [[ ]] Is the mean height of sunflowers different in sun and shade? [[ ]]
A: Correlation, chi-squared, t-test.
6. The mean mass of an apple is 150 g, and the SD is 10 g. About 95% of the apples are between which two masses?
{2}
A: 2 SDs = 20 g. So between 130 g and 170 g.

## Competent

7. A t-test on two brands of glue gives p = 0.21. A student writes, "The brands are the same." Fix this sentence, and explain your change.
{3}
A: *There was no significant difference between the brands (p = 0.21).* The test can't show that they're the same. It only shows that luck could easily give a gap this big.
8. 60 people choose a drink: 28 choose A, 20 choose B and 12 choose C. Use chi-squared to find out if one is more popular.
{5}
A: Expect 20 for each. 8² ÷ 20 = 3.2. 0² ÷ 20 = 0. (−8)² ÷ 20 = 3.2. Total: 6.4. The limit for 3 choices is 5.99, so it's significant. People didn't choose the drinks equally.
9. A graph has error bars, but nothing says what they are. Explain why this is a problem.
{2}
A: SD, SE and 95% confidence intervals have very different lengths for the same data. You can't tell how sure the writer is.

## Proficient

10. A student measures 4 plants in each group and gets p = 0.09. Explain what they should do next.
{3}
A: It isn't significant, so they can't tell yet. With only 4 plants, the test could miss a real difference. They should repeat the experiment with many more plants, and choose the number before they start.
11. A company tests its tablet on 50 000 people. Sleep increases by 1 minute, and p = 0.001. Should you buy it? Explain.
{3}
A: Probably not. The result is significant, so it's probably not luck. But 1 minute is too small to matter. A huge sample can find tiny differences.
12. A set of 5 points has r = 0.7. A student says, "That's a strong link." Evaluate this.
{2}
A: With only 5 points, luck can easily give r = 0.7. They need more data, and they should look at the scatter graph.

## Mastery

13. A magazine tests 40 star-sign claims. Two of them have p < 0.05. It prints, "Science proves two star-sign claims!" Evaluate this.
{4}
A: Luck gives p < 0.05 about 1 time in 20. In 40 tests, you'd expect about 2 by luck alone. So this is what you'd see if none of the claims were true. They should test those two again with new people. "Proves" is also too strong.
14. You want to know if a new running shoe is faster. Plan the experiment **and** the statistics, before you collect any data.
{8}
A: For example: ask 20 runners to run 100 m in both shoes on different days. Choose at random which shoe each runner wears first. Keep the track and the warm-up the same. Find the mean difference. Use a t-test with a 1 at the end, because the same people are in both groups. Decide before you start that p < 0.05 is significant. Report the size of the difference too, because a tiny gain may not matter.

# Self-check

## Emerging

- I can say what a small standard deviation means.
- I can say if a p-value is less than 0.05.
- I can recognise a strong and a weak correlation from r.

## Developing

- I can work out a standard deviation with a spreadsheet, or by hand.
- I can choose the right test for my data.
- I can describe what an error bar shows.

## Competent

- I can explain what a p-value means in my own words.
- I can do a chi-squared test and write a conclusion.
- I can report a result with the word "significant" used correctly.

## Proficient

- I can explain why "not significant" doesn't mean "no difference".
- I can explain the difference between a significant result and an important one.

## Mastery

- I can evaluate how other people use statistics.
- I can plan my statistics before I collect my data.
