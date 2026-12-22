---
title: Big data
outcome: SC5-DA2-01
rubric: Big data
pages:
  - skills/data-science.md
words: Big data, Citizen science, Valid, Reliable, Descriptive statistics, Outlier, Univariate, Bivariate, Correlation, Causation, Third variable
---
# Notes: skills/data-science.md

## Big data

Three features: [[volume]] (how much), [[variety]] (how many types) and [[velocity]] (how fast it is collected).

| How it is collected | An example | What it is used for |
| --- | --- | --- |
| Sensors and satellites | | |
| Citizen science | | |
| Health records | | |
| Phones and apps | | |

Large datasets give more reliable results because [[errors and unusual values have less effect]]. But they can be [[biased]] if some groups are missing.

## Descriptive statistics

| Statistic | What it tells me | How to find it |
| --- | --- | --- |
| Mean | [[the average]] | [[add them up and divide by how many]] |
| Median | [[the middle value]] | [[put them in order and find the middle]] |
| Mode | [[the most common value]] | [[find the value that appears most]] |
| Range | [[how spread out the data is]] | [[highest − lowest]] |

An outlier is [[a value far from the rest]]. When there is an outlier, use the [[median]].

**My worked example.** Choose seven numbers and find all four statistics.

{4}

## Univariate and bivariate analysis

Univariate means looking at [[one]] variable. Bivariate means looking at [[two]] variables together.

{box 50: Sketch three scatter graphs: positive, negative and no correlation.}

## Correlation is not causation

Correlation means [[two variables change together]]. Causation means [[one makes the other change]].

{box 45: Draw a diagram of a third variable that causes two others.}

Three questions to ask when I see a correlation:

{3}

## Using a large dataset

The steps are: ask a [[question]], [[clean]] the data, analyse one variable, then [[two]] variables, then write a [[conclusion]].

| To find | Spreadsheet formula |
| --- | --- |
| Mean | [[=AVERAGE(B2:B500)]] |
| Median | [[=MEDIAN(B2:B500)]] |
| Number of values | [[=COUNT(B2:B500)]] |

## Using data fairly

Three ethical questions to ask about data on people:

{3}

# Investigation: Analyse a dataset

**Aim:** To find out whether sleep is linked to reaction time.

This is practice data for 20 students. Do it by hand, or type it into a spreadsheet.

| Student | Sleep (h) | Reaction time (ms) | Student | Sleep (h) | Reaction time (ms) |
| --- | --- | --- | --- | --- | --- |
| 1 | 5.0 | 341 | 11 | 7.5 | 285 |
| 2 | 5.5 | 330 | 12 | 7.5 | 270 |
| 3 | 6.0 | 318 | 13 | 8.0 | 268 |
| 4 | 6.0 | 325 | 14 | 8.0 | 279 |
| 5 | 6.5 | 305 | 15 | 8.0 | 262 |
| 6 | 6.5 | 312 | 16 | 8.5 | 265 |
| 7 | 7.0 | 290 | 17 | 8.5 | 258 |
| 8 | 7.0 | 301 | 18 | 9.0 | 255 |
| 9 | 7.0 | 296 | 19 | 9.0 | 610 |
| 10 | 7.5 | 280 | 20 | 9.5 | 250 |

**Part A: one variable**

| Reaction time | All 20 students | Without student 19 |
| --- | --- | --- |
| Mean (ms) | [[305]] | [[289]] |
| Median (ms) | [[287.5]] | [[285]] |
| Range (ms) | [[360]] | [[91]] |

**Part B: two variables**

{grid 100: Draw a scatter graph of reaction time (vertical axis) against sleep (horizontal axis). Leave out student 19. Draw a trend line.}

### Analysis

1. What effect does student 19 have on the mean and on the median?
{2}
2. When is it fair to leave out an outlier?
{2}
3. Describe the direction and strength of the correlation.
{2}
4. Does this data show that more sleep *causes* faster reactions? Explain.
{3}
5. What decision could a school make with this data? Who would it affect?
{3}

A: 1. The mean rises by 16 ms, but the median rises by only 2.5 ms.
2. If you have a good reason, such as a mistake in measuring, and you say that you left it out.
3. Negative and strong: more sleep goes with shorter reaction times, and the points are close to the line.
4. No. It shows a correlation. A third variable, such as stress or caffeine, could affect both. You would need an experiment in which the same people sleep for different lengths of time.
5. For example: start school later. It would affect students, families, teachers, buses, sport and jobs, so more data is needed first.

# Practice

## Emerging

1. Use this table. Which town had the most rain in June? [[ ]] How much rain did Dubbo have in July? [[ ]]

| Rain (mm) | June | July | August |
| --- | --- | --- | --- |
| Dubbo | 42 | 38 | 35 |
| Sydney | 133 | 96 | 80 |
| Broken Hill | 21 | 17 | 18 |
A: Sydney. 38 mm.
2. Find the mean of 4, 6 and 11. [[ ]]
A: 21 ÷ 3 = 7
3. In summer, more people buy sunglasses and more people get mosquito bites. Do sunglasses cause mosquito bites? [[ ]]
A: No. Summer (hot weather) causes both.
4. A canteen sold 80 wraps and 15 pies on Monday. It can make more of only one. Which should it be? Use the data.
{1}
A: Wraps, because many more were sold.

## Developing

5. Outline two ways that large datasets are collected.
{2}
A: Any two of: satellites and sensors, citizen science, health records, phones and apps, surveys.
6. Find the mean, median and range: 12, 7, 9, 15, 7.
{3}
A: Mean: 50 ÷ 5 = **10**. Median: 7, 7, **9**, 12, 15. Range: 15 − 7 = **8**.
7. Describe the difference between correlation and causation.
{2}
A: Correlation means that two things change together. Causation means that one makes the other change.
8. Draw a scatter graph of this data. Is the correlation positive, negative or none? [[ ]]

| Temperature (°C) | 18 | 21 | 24 | 27 | 30 | 33 |
| --- | --- | --- | --- | --- | --- | --- |
| Cold drinks sold | 22 | 30 | 41 | 47 | 62 | 70 |

{grid 70}
A: Positive. The points go up from left to right.
9. Write a question that you could answer with 50 years of weather records.
{1}
A: For example: *Has the number of days over 35 °C each year changed in my town?*

## Competent

10. Outline how a citizen science project such as FrogID collects data, and how the data is used.
{3}
A: People record frog calls on their phones. Experts identify the species. The time and place go into a large dataset, which shows where each species lives and how this changes, so that it can be protected.
11. Compare the two classes with the mean and the range.

| Quiz mark out of 20 | | | | | |
| --- | --- | --- | --- | --- | --- |
| Class A | 12 | 13 | 12 | 14 | 14 |
| Class B | 5 | 19 | 13 | 20 | 8 |
{4}
A: Both have a mean of 13. Class A's range is 2, and Class B's is 15. So they are the same on average, but Class B's marks are much more spread out, and some students there may need help.
12. Is each one causal or only a correlation? Explain: (a) longer exposure to the sun and more sunburn (b) taller children and better reading.
{4}
A: (a) Causal: UV damages skin, and this has been tested. (b) Correlation: age is the third variable. Older children are taller and read better.
13. Explain why scientists use thousands of weather stations, not one, to check whether the world is warming.
A: One station can be affected by local changes, such as new buildings, or by errors. Thousands of stations cover the whole world, and errors have less effect on the average, so the result is more valid.

## Proficient

14. Describe the direction and strength of this correlation. Use the trend line to predict the reaction time of someone who sleeps for 7.5 hours.

![Scatter graph of sleep and reaction time](images/skills/data-science/scatter-line.svg)
{3}
A: Negative and strong. About 290 ms (285 to 295).
15. The incomes of 7 people (in thousands of dollars) are 52, 58, 60, 61, 64, 70 and 950. Find the mean and the median. Justify which describes the group better.
{4}
A: Mean: 1315 ÷ 7 = **188**. Median: **61**. The median is better: six of the seven people earn far less than 188, because one very high income pulls up the mean.
16. A study finds that students who eat breakfast get better marks. Propose two third variables that could explain this.
{4}
A: For example: family income (families with more money may have more food and more help with study), and sleep (students who wake up on time have time for breakfast and are more alert).
17. A drug was tested on 10 people and helped 7. Another was tested on 10 000 people and helped 6500. Which result do you trust more? Explain.
{3}
A: The second. With 10 people, one or two different results change the percentage a lot. With 10 000, chance has very little effect, so 65% is likely to be close to the true value.
18. You have a spreadsheet of 20 000 bird sightings, with the species, date and suburb. Describe how you would use sort, filter, a formula and a graph to find out if magpies are becoming less common in your suburb.
{5}
A: Filter by species (magpie) and suburb. Use a formula to count the sightings for each year. Divide by the total number of all bird sightings in that suburb each year, in case more people are recording. Graph the result against the year and add a trend line.

## Mastery

19. A city used a phone app to find potholes. The phone feels a bump and sends the location. Most repairs were then done in richer suburbs. Evaluate the data and the decision.
{7}
A: The dataset was large but biased. Fewer people in poorer suburbs, and fewer older people, had new smartphones or the app, so their potholes weren't counted. The council treated "few reports" as "few potholes". Improve it: put sensors on garbage trucks or buses that visit every street, adjust for the number of app users, and check with inspections.
20. For 50 years, countries where people eat more chocolate have won more Nobel Prizes for their size. Assess whether chocolate causes prizes.
{6}
A: It is very unlikely. Wealth is a likely third variable: rich countries buy more chocolate *and* spend more on universities. The data is for countries, not for the winners, so we don't know if they ate chocolate. There is no good explanation of how it would work, and there has been no experiment.
21. A fitness app sells its users' heart data to an insurance company, with names removed. Evaluate the ethical issues.
{7}
A: Consent: few users read the terms. Privacy: with location and age, a person may still be identified. Fairness: people with poor health could be charged more. Possible benefit: large health datasets help research. Judgement (example): it is acceptable only for medical research, with separate and clear consent, and it should be illegal to use it to set prices for individuals.
22. Plan your own analysis of a large dataset, such as the climate records of the Bureau of Meteorology.

| Part | My plan |
| --- | --- |
| Question | |
| Dataset, and where it is from | |
| How I will clean it | |
| One-variable analysis | |
| Two-variable analysis | |
| Possible bias or limits | |
| Who could use the result? | |
{0}
A: A strong plan has a question that the data can really answer, says how errors and gaps are handled, names the statistics and the graph, and is honest about limits (for example, a weather station that was moved in 1985).
23. Two schools compare their mean marks: 71 and 73. The range at both is 60, and each tested 25 students. A newspaper says that the second school is better. Judge whether the difference is meaningful.
{5}
A: Probably not. The difference (2 marks) is tiny compared with the spread (60). With only 25 students, chance could easily cause it. One or two different students could reverse it. You would need results from many more students over several years, and to know whether the schools have similar students.
