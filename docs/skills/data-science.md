# Data science: claims, pseudoscience and big data

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Data science 2** (SC5-DA2-01)

    - [Investigate how knowledge is checked through hypothesis testing and peer review](#how-science-checks-itself)
    - [Build and use criteria to judge whether online content is valid and reliable](#judging-online-content)
    - [Identify a claim that can be tested by investigation](#testing-claims)
    - [Explain the evidence and reasoning behind conclusions about claims](#claim-evidence-and-reasoning)
    - [Write a scientific argument showing how evidence supports a claim](#claim-evidence-and-reasoning)
    - [Explain the difference between science and pseudoscience with examples](#science-or-pseudoscience)
    - [Identify pseudoscientific claims](#spotting-pseudoscience-in-the-media)
    - [Investigate pseudoscience in popular media](#spotting-pseudoscience-in-the-media)
    - [Investigate how data or its analysis can be distorted to support a viewpoint](#how-data-can-be-distorted)
    - [Decide whether a claim or theory is pseudoscientific](#science-or-pseudoscience)
    - [Outline the features, collection and uses of large datasets](#big-data)
    - [Use a large dataset to develop and test a question](#using-a-large-dataset) *(practical)*
    - [Do a descriptive analysis of a large dataset](#descriptive-statistics) *(practical)*
    - [Outline how descriptive statistics help show patterns](#descriptive-statistics)
    - [Do a univariate and a bivariate analysis of large datasets](#univariate-and-bivariate-analysis) *(practical)*
    - [Recognise the difference between causation and correlation](#correlation-is-not-causation)
    - [Explore how large datasets and statistics validate findings](#big-data)
    - [In context: use data to make and assess a decision about a familiar issue](#in-context-using-data-to-make-a-decision)

    Points marked *practical* need a class activity too. This page has the background.

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**Scientists test claims with evidence, and check each other's work through peer review. Pseudoscience looks like science but doesn't follow these rules. Data can be used honestly or twisted to mislead. Large datasets, analysed with statistics, help us find real patterns, but a pattern alone doesn't prove one thing causes another.**

!!! info "Before you start"
    - A **hypothesis** is a testable idea (see [Proposing](proposing.md)).
    - You can calculate a **mean** and draw **graphs** (see [Processing](processing.md)).
    - You can judge **secondary sources** (see [Problem solving](problem-solving.md#judging-secondary-sources)).

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Workbooks: Big data and Evaluating claims"
    Make your own notes as you read. Each printable workbook has note scaffolds, practice questions at every level of the [rubric](../resources/rubrics.md), a self-check and answers.

    - [Big data (PDF)](../files/workbooks/big-data.pdf)
    - [Evaluating claims (PDF)](../files/workbooks/evaluating-claims.pdf)
<!-- /workbook-link -->

## How science checks itself

Scientific knowledge isn't just one person's opinion. It's checked in several ways before it is accepted.

1. **Hypothesis testing.** A scientist makes a testable prediction and designs an investigation that could show it is **wrong**. If the results match the prediction again and again, confidence grows.
2. **Peer review.** Before research is published in a scientific journal, other experts in the same field (**peers**) check it. They look for mistakes in the method, analysis and conclusions, and can reject it or ask for changes.
3. **Replication.** Other scientists repeat the investigation. If they get the same results, the finding is more **reliable**.
4. **Revision.** If new evidence doesn't fit, ideas are changed or replaced. Scientific knowledge is strong because it can change.

!!! tip "Picture it: marking your friend's essay"
    Before you hand in an essay, a friend reads it and finds mistakes that you missed. Peer review is the same, but the readers are experts, they often don't tell you who they are, and their job is to look for problems. It isn't perfect, but it catches a lot of mistakes.

**One study is only a start.** Any single study can be wrong by chance. When ten different teams in different countries get the same result, it is very unlikely to be luck.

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

### Can science answer this question?

An **investigable** question can be answered by collecting data. Some important questions can't be answered in this way.

| Question | Investigable? | Why? |
| --- | --- | --- |
| Does music affect how many words you can remember? | Yes | You can change the music and count the words |
| Is it wrong to test make-up on animals? | No | It is about values. Data can help, but it can't decide |
| Which song is the best? | No | It is an opinion |
| Is there life on a planet 1000 light years away? | Not yet | It can be tested in theory, but we don't have the technology |

Also check your **resources**: time, equipment, money, safety and permission. "Does a high-sugar diet shorten human lives?" is investigable, but not by you in two weeks.

???+ example "Worked examples: making a claim testable"

    === "1. Follow: an energy drink"

        An ad says, "PowerUp gives you wings!" Turn it into a claim that you can test.

        **Step 1. Find the vague part.** "Gives you wings" can't be measured.

        **Step 2. Ask what they want you to believe.** That it makes you faster or more awake.

        **Step 3. Choose something to measure.** Time to run 100 m.

        **Step 4. Write it.** *People who drink one can of PowerUp run 100 m faster than people who drink a similar drink with no caffeine.*

    === "2. Less help: a shampoo"

        "Makes your hair 3 times stronger!"

        - **Vague part:** stronger than what?
        - **Measure:** the weight that one hair can hold before it breaks.
        - **Testable claim:** *Hair washed with this shampoo holds more weight than hair washed with water.*

    === "3. Your turn: a phone sticker"

        An online shop sells a sticker for your phone that "protects you from harmful energy". Make a testable claim, then plan a test.

        **Step 1.** What is vague here?

        ??? success "Check step 1"
            "Harmful energy" and "protects".

        **Step 2.** What could you measure?

        ??? success "Check step 2"
            The strength of the phone signal (radio waves), with and without the sticker.

        **Step 3.** Write the claim and a fair test.

        ??? success "Check step 3"
            *The sticker lowers the strength of the radio waves from a phone.* Measure the signal at the same place and distance with the same phone, with the sticker, without it, and with an ordinary sticker. Repeat 10 times. (If it did block the signal, your phone would stop working well.)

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

**Why do people believe it?** It isn't because they are silly. Pseudoscience is persuasive because it gives simple answers and hope, uses words that sound scientific, and tells stories that are easy to remember. We also tend to notice the times it "worked" and forget the times it didn't. This is called **confirmation bias**.

**Why does it matter?** It can cost people a lot of money. It can also be dangerous if someone uses it *instead of* medical treatment.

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

**How to fix a misleading graph:** start the axis at zero (or mark clearly that it doesn't), show all of the data, label the axes with units, and give the number of people or things that were measured. Then ask if the difference still looks important.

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

!!! tip "Try it: how big should a sample be?"
    Dig into a **[barrel of lollies](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=sample){target="_blank" rel="noopener"}**, test an ad with **[surveys of 5, 50 and 500 people](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=sample&part=size){target="_blank" rel="noopener"}**, and use 25 small packs to **[predict a family pack](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=sample&part=pack){target="_blank" rel="noopener"}**. Then see why a huge sample can **[still be wrong](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=sample&part=who){target="_blank" rel="noopener"}**.

## Analysing data

### Descriptive statistics

*Analysing your own experiment? See [Statistics: what do your results really say?](statistics.md)*

**Descriptive statistics** summarise a dataset with a few numbers, so patterns are easier to see.

| Statistic | What it tells you | How to find it |
| --- | --- | --- |
| **Mean** | The average | Add all values, divide by how many there are |
| **Median** | The middle value | Put values in order and find the middle |
| **Mode** | The most common value | The value that appears most often |
| **Range** | How spread out the data is | Highest value − lowest value |

???+ example "Worked examples: describing a dataset"

    === "1. Follow: with an outlier"

        Reaction times (in ms) of 7 students: 250, 310, 280, 250, 900, 270, 260

        **Step 1. Mean.** Add them: 2520. Divide by 7: **360 ms**

        **Step 2. Median.** Put them in order: 250, 250, 260, **270**, 280, 310, 900. The middle one is **270 ms**.

        **Step 3. Mode.** The most common is **250 ms**.

        **Step 4. Range.** 900 − 250 = **650 ms**

        **Step 5. Which describes the group best?** Six of the seven students were faster than 360 ms, so the mean isn't typical. The 900 ms result is an **outlier** that pulls the mean up. It hardly changes the median, so the **median** is better here.

    === "2. Less help: an even number of values"

        Hours of screen time for 6 students: 2, 5, 3, 4, 3, 7

        - **Mean:** 24 ÷ 6 = **4 h**
        - **Median:** in order: 2, 3, **3, 4**, 5, 7. There are two middle values, so go halfway: **3.5 h**
        - **Mode:** **3 h**. **Range:** 7 − 2 = **5 h**

    === "3. Your turn: house prices"

        Five houses in a street sold for (in thousands of dollars) 800, 820, 850, 830 and 3700. Which statistic best describes a typical house in the street?

        **Step 1.** Find the mean.

        ??? success "Check step 1"
            7000 ÷ 5 = **1400** ($1.4 million)

        **Step 2.** Find the median.

        ??? success "Check step 2"
            In order: 800, 820, **830**, 850, 3700. The median is **830** ($830 000).

        **Step 3.** Choose one, and justify it.

        ??? success "Check step 3"
            The **median**. Four of the five houses cost well under $1.4 million, because one very expensive house pulls the mean up. This is why news reports use the median house price.

!!! tip "Try it: Data Lab"
    Drag results along a number line and watch what happens to the mean and the median in **[Move the dots](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=average){target="_blank" rel="noopener"}**. Then decide what to do with five **[odd results](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=odd){target="_blank" rel="noopener"}**, and analyse **[an investigation](https://classroom-sims.xtattik.workers.dev/data-lab/?mode=investigate){target="_blank" rel="noopener"}** with help or on your own.

### Univariate and bivariate analysis

- **Univariate** analysis looks at **one variable** at a time: for example, the spread of everyone's reaction times, using descriptive statistics and a **histogram** (a column graph of how many values fall in each range).
- **Bivariate** analysis looks at **two variables together** to see if they're related: for example, hours of sleep and reaction time, shown on a **scatter graph**.

<figure markdown="span">
  ![Three scatter graphs. Positive correlation: points go up from left to right, as one variable increases the other increases. Negative correlation: points go down from left to right. No correlation: points are scattered with no pattern](../images/skills/data-science/correlation.svg)
  <figcaption>Scatter graphs show whether two variables are related.</figcaption>
</figure>

<figure markdown="span">
  ![A scatter graph of hours of sleep and reaction time for 14 students. The points go down from left to right and are close to a straight trend line](../images/skills/data-science/scatter-line.svg)
  <figcaption>Describe both the direction and the strength.</figcaption>
</figure>

| Describe… | Look at… | Words to use |
| --- | --- | --- |
| **Direction** | Does the trend line go up or down? | Positive, negative or none |
| **Strength** | How close are the points to the line? | Strong, moderate or weak |

### Correlation is not causation

A **correlation** means two variables change together. **Causation** means one actually **causes** the other.

Example: towns with more fire trucks have more house fires. Do fire trucks cause fires? No. **Bigger towns** have both more fire trucks and more houses that could catch fire. Town size is a **third variable** causing both.

<figure markdown="span">
  ![Hot weather causes more ice cream to be sold and also causes more people to swim, so more sharks are seen. Ice cream and sharks are only correlated](../images/skills/data-science/third-variable.svg)
  <figcaption>Ice cream doesn't attract sharks. Hot weather is behind both.</figcaption>
</figure>

**Three questions to ask when you see a correlation**

1. Could it be the **other way around**? (Do people exercise because they are healthy, or are they healthy because they exercise?)
2. Could a **third variable** cause both?
3. Could it be **chance**? (This is likely if the sample is small.)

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

**In a spreadsheet**, these formulas do the work for a column of data in cells B2 to B500:

| To find | Type |
| --- | --- |
| Mean | `=AVERAGE(B2:B500)` |
| Median | `=MEDIAN(B2:B500)` |
| Range | `=MAX(B2:B500)-MIN(B2:B500)` |
| How many values | `=COUNT(B2:B500)` |

Use **Sort** to find the highest and lowest values quickly, and **Filter** to show only some rows, such as one town. To see a relationship, select two columns, insert a **scatter chart** and add a **trend line**.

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

### Using data fairly

Large datasets are often about *people*, so there are ethical questions to ask.

- **Consent:** did people agree, and did they understand what they agreed to?
- **Privacy:** could someone be identified, even with the names removed?
- **Bias:** who is missing? A survey on a phone app leaves out people with no smartphone.
- **Use:** is it being used for the reason that it was collected? Who benefits, and who could be harmed?
- **Data about communities:** Aboriginal and Torres Strait Islander Peoples have the right to decide how data about their communities is collected, stored and used. This is called **data sovereignty**.

??? extension "Extension: sample size and confidence"

    Imagine flipping a coin 4 times and getting 3 heads (75%). You wouldn't conclude the coin is unfair, because 4 flips is too few. With 1000 flips, 750 heads would be very strong evidence that something is up. Scientists use statistics to calculate how likely it is that a result happened just by **chance**. The bigger the sample, the more confident they can be that a pattern is real. This is why medical trials test thousands of people.

    The [statistics extension page](statistics-extension.md#could-it-be-luck-the-p-value) shows you how to do this for your own results.

    **Try it:** the **[Statistics Lab](https://classroom-sims.xtattik.workers.dev/stats-lab/?mode=luck){target="_blank" rel="noopener"}** shows how scientists work out if a result could be luck. It goes beyond Stage 5, and it is optional.

## Test yourself

One question for each level of the topic [rubric](../resources/rubrics.md). Answer it before you open the answer. The [workbook](../resources/workbooks.md) has many more.

1. **Emerging.** Find the claim in this ad: "I love SuperSleep tea! You'll fall asleep twice as fast." Is every claim in an ad true?

    ??? success "Answer 1"
        The claim is that **you'll fall asleep twice as fast**. ("I love it" is an opinion.) No: a claim needs evidence.

2. **Developing.** Find the mean, median and range of: 4, 9, 5, 6, 6.

    ??? success "Answer 2"
        Mean: 30 ÷ 5 = **6**. Median: in order 4, 5, 6, 6, 9 → **6**. Range: 9 − 4 = **5**.

3. **Competent.** A company says that its magnetic bracelet "balances your energy". Explain, with two reasons, why this is pseudoscience.

    ??? success "Answer 3"
        "Balances your energy" is vague, so it can't be measured or tested. The evidence is usually stories from customers, not a controlled test. (Other reasons: no peer review, and the company profits from it.)

4. **Proficient.** A study of 5000 students finds that those with more books at home get better marks. A politician says, "Give every home 100 books and marks will rise." Explain the problem with this reasoning.

    ??? success "Answer 4"
        It treats correlation as causation. A **third variable** could cause both. For example, parents with more time, money or education may buy more books *and* help more with school work. Extra books alone might not change marks. To test it, give books to half of a large group of families, chosen at random, and compare the marks later.

5. **Mastery.** A phone app collects data from 2 million users and finds that the average person walks 9000 steps a day. A council uses this to decide that nobody needs more footpaths. Evaluate the decision.

    ??? success "Answer 5"
        The dataset is large, but it is **biased**: people who use a step app are likely to be more active than average, and older people and people with a disability may be missing. An average also hides the people who walk very little. It doesn't say *where* people walk, or why. The data doesn't support the decision. Better data: a random survey of local people of all ages, counts on local streets, and asking people what stops them from walking.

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
| Third variable | A hidden variable that causes two others to change together. |
| Confirmation bias | Noticing the evidence that fits what you already believe, and ignoring the rest. |
