# Data science: claims, pseudoscience and big data

**Scientists test claims with evidence, and check each other's work through peer review. Pseudoscience looks like science but doesn't follow these rules. Data can be used honestly or twisted to mislead. Large datasets, analysed with statistics, help us find real patterns, but a pattern alone doesn't prove one thing causes another.**

!!! info "Before you start"
    - A **hypothesis** is a testable idea (see [Proposing](proposing.md)).
    - You can calculate a **mean** and draw **graphs** (see [Processing](processing.md)).
    - You can judge **secondary sources** (see [Problem solving](problem-solving.md#judging-secondary-sources)).

<!-- Syllabus points covered (codes from specs/stage-5-syllabus-map.md):
  DA2-02 hypothesis testing and peer review
  DA2-03 criteria to judge whether online content is valid and reliable
  DA2-04 claims that can be tested by investigation
  DA2-05 evidence and reasoning behind conclusions about claims
  DA2-06 writing a scientific argument
  DA2-07, DA2-08, DA2-10 science vs pseudoscience; spotting it in media
  DA2-09 how data or its analysis can be distorted
  DA2-11, DA2-12, DA2-16 large datasets: features, collection, uses, validating findings
  DA2-13 descriptive, univariate and bivariate analysis (hard)
  DA2-14 descriptive statistics show patterns
  DA2-15 causation vs correlation
  DA2-17 in context: using data to make a decision about a familiar issue -->

## How science checks itself

Scientific knowledge isn't just one person's opinion. It's checked in several ways before it is accepted.

1. **Hypothesis testing.** A scientist makes a testable prediction and designs an investigation that could show it is **wrong**. If the results match the prediction again and again, confidence grows.
2. **Peer review.** Before research is published in a scientific journal, other experts in the same field (**peers**) check it. They look for mistakes in the method, analysis and conclusions, and can reject it or ask for changes.
3. **Replication.** Other scientists repeat the investigation. If they get the same results, the finding is more **reliable**.
4. **Revision.** If new evidence doesn't fit, ideas are changed or replaced. Scientific knowledge is strong because it can change.

!!! misconception "Common mix-up"
    **Wrong idea:** If scientists change their minds, it means science can't be trusted.

    **Actually:** Changing ideas when new evidence appears is how science **works**. A field that never changes its ideas, no matter what the evidence says, isn't behaving scientifically.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/rOCQZ7QnoN0?rel=0" title="Peer Review in 3 Minutes (NC State Libraries)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Peer Review in 3 Minutes</strong> (NC State Libraries; 3:15)</p>

## Judging online content

Anyone can post anything online. Use these criteria to decide if content is **valid** (accurate) and **reliable** (trustworthy and consistent).

| Criterion | Questions to ask |
| --- | --- |
| **Source** | Who made it? A scientist, university, government agency or museum? Or an anonymous account? |
| **Purpose** | Is it trying to inform, or to sell, persuade or get clicks? |
| **Evidence** | Does it show data and link to the original research? |
| **Currency** | Is it recent? Has newer research replaced it? |
| **Consistency** | Do other independent, reliable sources say the same thing? |
| **Language** | Is it calm and careful, or full of emotional words like "miracle", "shocking" or "they don't want you to know"? |

**Lateral reading:** professional fact-checkers don't just read one page closely. They open **new tabs** and search for what other reliable sources say about the claim and the website itself.

## Testing claims

A **claim** is a statement that something is true. A **testable claim** makes a prediction you could check with an investigation.

| Claim | Testable? |
| --- | --- |
| "This sunscreen blocks 98% of UV rays." | **Yes**: measure UV with and without it. |
| "Paper towel brand A absorbs more water than brand B." | **Yes**: a fair test. |
| "This crystal gives you positive energy." | **No**: "positive energy" isn't defined or measurable. |
| "This is the best phone ever made." | **No**: it's an opinion. |

### Claim, evidence and reasoning

A **scientific argument** links a claim to evidence using reasoning. Use **CER**:

| Part | What it does | Example |
| --- | --- | --- |
| **Claim** | Answers the question | Brand A paper towel absorbs more water than brand B. |
| **Evidence** | Data that supports the claim | Across 5 trials, brand A absorbed an average of 42 mL and brand B 31 mL. |
| **Reasoning** | Explains **why** the evidence supports the claim, using science | The test was fair (same size sheets, same time in water) and the difference was consistent in all 5 trials, so it is unlikely to be due to chance. Brand A may have thicker layers with more space between fibres to hold water. |

Finish with a **limitation**: *"Only one roll of each brand was tested, so the results may not apply to every roll."*

## Science or pseudoscience?

**Pseudoscience** ("pseudo" means false) is a belief or practice that claims to be scientific but doesn't follow scientific methods.

| Science | Pseudoscience |
| --- | --- |
| Makes **testable** claims that could be shown wrong | Claims are vague or can't be tested |
| Based on **data** from controlled investigations | Based on stories (**anecdotes**) and testimonials |
| Checked by **peer review** and **replication** | Avoids independent testing |
| **Changes** when new evidence appears | Stays the same no matter what the evidence shows |
| Explains why results might be wrong (limitations) | Explains away every failed test |
| Uses words carefully, with clear meanings | Uses scientific-sounding words loosely ("quantum", "energy", "detox", "toxins") |

**Examples of pseudoscience:** astrology (horoscopes), magnetic or "energy" bracelets for health, homeopathy, detox foot pads, and claims that a product "boosts your immune system" with no evidence.

### Spotting pseudoscience in the media

Watch for these warning signs in ads and posts:

- testimonials instead of data: *"It changed my life!"*
- vague science words: *"harnesses natural frequencies"*
- claims that it cures many unrelated problems
- *"Scientists hate this one trick"* or *"what doctors won't tell you"*
- a celebrity rather than an expert backing it
- no link to published research, or links only to the company's own website.

!!! misconception "Common mix-up"
    **Wrong idea:** If something worked for my friend, it must work.

    **Actually:** One person's story isn't a fair test. They might have got better anyway, or it might be the **placebo effect** (feeling better because you expect to). Only a controlled test with many people can show whether something really works.

??? extension "Extension: Karl Popper and testable ideas"

    The philosopher Karl Popper argued that a scientific idea must be **falsifiable**: there must be some result that could show it is wrong. This video explains his idea and how it separates science from pseudoscience.

    <div class="video"><iframe src="https://www.youtube-nocookie.com/embed/-X8Xfl0JdTQ?rel=0" title="Karl Popper, Science, & Pseudoscience (CrashCourse)" loading="lazy" allowfullscreen></iframe></div>

    <p class="video-caption">🎥 <strong>Karl Popper, Science, & Pseudoscience</strong> (CrashCourse; 8:57)</p>

## How data can be distorted

Data can be presented in ways that mislead, sometimes by accident and sometimes on purpose.

<figure markdown="span">
  ![Two column graphs of the same data: drink A sales 50, drink B sales 52. On the left, the vertical axis starts at zero and the two columns look almost the same height. On the right, the vertical axis starts at 49, so drink B's column looks more than three times taller than drink A's](../images/skills/data-science/misleading-axis.svg)
  <figcaption>The same data. Cutting off the bottom of the axis makes a tiny difference look huge.</figcaption>
</figure>

| Trick | What it does | What to check |
| --- | --- | --- |
| **Cut-off axis** | Starting the vertical axis above zero exaggerates differences | Where does the axis start? |
| **Cherry-picking** | Showing only the data that supports a view, such as one cold week to "disprove" global warming | Is this all the data, or just part of it? |
| **Tiny samples** | "4 out of 5 people prefer it!" (but only 5 people were asked) | How many were tested? |
| **Missing comparison** | "Sales up 200%!" (from 1 to 3) | Compared with what? What are the actual numbers? |
| **No control group** | Showing improvement without comparing to people who didn't use the product | Was there a fair comparison? |
| **Correlation as causation** | Claiming one thing causes another because they happen together | Could something else cause both? |

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/E91bGT9BjYk?rel=0" title="How to spot a misleading graph (TED-Ed)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>How to spot a misleading graph</strong> (TED-Ed; 4:10)</p>

## Big data

**Big data** means very large datasets, often millions of values, that are too big to analyse by hand.

**Features of big data:**

- **Volume:** a huge amount of data
- **Variety:** many types (numbers, images, sounds, locations)
- **Velocity:** collected very fast, often continuously.

**How it's collected:**

- **Sensors and satellites:** weather stations, ocean buoys, satellites measuring sea level and temperature (see [Climate change](../earth-and-space/climate-change.md#satellites-watching-the-whole-planet))
- **Citizen science:** members of the public collect data. In the Australian Museum's **FrogID** project, people record frog calls on their phones; the **Atlas of Living Australia** collects millions of records of where species have been seen.
- **Medical and health records**, smartphones, fitness watches and online activity.

**How it's used:** predicting weather, tracking disease outbreaks, managing traffic, finding new medicines, mapping endangered species, and spotting patterns that small studies would miss.

**Why big datasets make findings more valid:** with lots of data, random errors and unusual results have less effect on the average, so real patterns are easier to see. Findings that hold up across large datasets collected in different places are more **reliable**. But big data can still be **biased** if it doesn't represent everyone (for example, if only some people have the app).

## Analysing data

### Descriptive statistics

**Descriptive statistics** summarise a dataset with a few numbers, so patterns are easier to see.

| Statistic | What it tells you | How to find it |
| --- | --- | --- |
| **Mean** | The average | Add all values, divide by how many there are |
| **Median** | The middle value | Put values in order and find the middle |
| **Mode** | The most common value | The value that appears most often |
| **Range** | How spread out the data is | Highest value − lowest value |

**Worked example:** reaction times (in ms) of 7 students: 250, 310, 280, 250, 900, 270, 260

1. **Mean:** (250 + 310 + 280 + 250 + 900 + 270 + 260) ÷ 7 = 2520 ÷ 7 = **360 ms**
2. **Median:** in order: 250, 250, 260, **270**, 280, 310, 900 → **270 ms**
3. **Mode:** **250 ms** (appears twice)
4. **Range:** 900 − 250 = **650 ms**

The 900 ms result is an **outlier** (someone wasn't paying attention?). It pulls the mean up a lot, but hardly changes the median. When there's an outlier, the median often describes the data better.

### Univariate and bivariate analysis

- **Univariate** analysis looks at **one variable** at a time: for example, the spread of everyone's reaction times, using descriptive statistics and a **histogram** (a column graph of how many values fall in each range).
- **Bivariate** analysis looks at **two variables together** to see if they're related: for example, hours of sleep and reaction time, shown on a **scatter graph**.

<figure markdown="span">
  ![Three scatter graphs. Positive correlation: points go up from left to right, as one variable increases the other increases. Negative correlation: points go down from left to right. No correlation: points are scattered with no pattern](../images/skills/data-science/correlation.svg)
  <figcaption>Scatter graphs show whether two variables are related.</figcaption>
</figure>

### Correlation is not causation

A **correlation** means two variables change together. **Causation** means one actually **causes** the other.

Example: towns with more fire trucks have more house fires. Do fire trucks cause fires? No. **Bigger towns** have both more fire trucks and more houses that could catch fire. Town size is a **third variable** causing both.

To show causation, scientists need:

- a **fair test** where only one variable is changed (when possible)
- a **scientific explanation** for how one causes the other
- results that are **repeated** in many studies and large datasets.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/8B271L3NtAw?rel=0" title="The danger of mixing up causality and correlation (TEDx Talks)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>The danger of mixing up causality and correlation</strong> (TEDx Talks; 5:57)</p>

### Using a large dataset

You can practise with real datasets, such as Bureau of Meteorology climate data or Atlas of Living Australia species records, opened in a spreadsheet.

1. **Ask a question** the data can answer: *"Has the average maximum temperature in my town increased since 1950?"*
2. **Clean the data:** remove blank rows or obvious errors, and note what you removed.
3. **Univariate:** calculate descriptive statistics for each decade.
4. **Bivariate:** graph temperature against year and describe the trend.
5. **Conclude:** answer the question, and mention limitations (missing years, station moved).

## In context: using data to make a decision

**Issue:** should our school start 30 minutes later?

| Step | What you'd do |
| --- | --- |
| **Question** | Do students who get more sleep do better at school? |
| **Data** | Survey students anonymously about sleep hours (with permission); collect reaction-time or quiz scores; look at published research on teenage sleep. |
| **Analyse** | Find the mean and median sleep time; draw a scatter graph of sleep against scores; describe any correlation. |
| **Consider other factors** | Could screen time, sport or part-time jobs affect both sleep and scores? |
| **Decide** | Combine the evidence with criteria such as bus timetables, sport and family needs (see [Problem solving](problem-solving.md#developing-criteria-and-assessing-solutions)). |
| **Assess the decision** | How confident are you? What extra data would help? |

??? extension "Extension: sample size and confidence"

    Imagine flipping a coin 4 times and getting 3 heads (75%). You wouldn't conclude the coin is unfair, because 4 flips is too few. With 1000 flips, 750 heads would be very strong evidence that something is up. Scientists use statistics to calculate how likely it is that a result happened just by **chance**. The bigger the sample, the more confident they can be that a pattern is real. This is why medical trials test thousands of people.

## Key words

| Term | Meaning |
| --- | --- |
| Peer review | Checking of research by other experts before it is published. |
| Replication | Repeating an investigation to see if the same results are found. |
| Valid | Accurate and actually measuring or showing what it claims to. |
| Reliable | Trustworthy and consistent when repeated. |
| Claim | A statement that something is true. |
| CER | Claim, evidence, reasoning: a structure for scientific arguments. |
| Pseudoscience | Beliefs or practices that claim to be scientific but don't follow scientific methods. |
| Anecdote | A personal story, not controlled evidence. |
| Placebo effect | Feeling better because you expect to, not because of the treatment. |
| Cherry-picking | Choosing only the data that supports your view. |
| Big data | Very large datasets that need computers to analyse. |
| Citizen science | Scientific research in which members of the public help collect data. |
| Descriptive statistics | Numbers that summarise data, such as mean, median, mode and range. |
| Outlier | A value much higher or lower than the rest. |
| Univariate | Analysing one variable at a time. |
| Bivariate | Analysing two variables together to look for a relationship. |
| Correlation | When two variables change together. |
| Causation | When one variable actually causes a change in another. |
