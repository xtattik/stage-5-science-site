# Motion

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Waves and motion** (SC5-WAM-02)

    - [Analyse distance, time, speed, displacement and velocity by experiment](#distance-and-displacement) *(practical)*
    - [Represent motion with motion diagrams](#motion-diagrams) *(practical)*
    - [Graph and analyse distance, time and speed results](#distancetime-graphs) *(practical)*
    - [Use graphs and formulas (v = d/t, a = Δv/t, F = ma) to relate the motion quantities](#speed-and-velocity)

    Points marked *practical* need a class activity too. This page has the background.

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**Motion is described by how far something travels, how long it takes and which direction it goes. From those, we can work out its speed, its velocity and its acceleration.** Scientists use a few exact words and three simple formulas to do this, and graphs to show it.

!!! info "Before you start"
    - Distance is measured in **metres (m)** and time in **seconds (s)**.
    - A **force** can make an object speed up, slow down or change direction (see [Forces and Newton's laws](forces-and-newtons-laws.md)).
    - You can draw a line graph with the **independent variable** on the x-axis (see [Processing](../skills/processing.md#graphing)).
    - You can substitute numbers into a formula and work it out on a calculator.

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Workbook: Motion and Newton's laws"
    Make your own notes as you read. The [printable workbook (PDF)](../files/workbooks/motion-and-forces.pdf) has note scaffolds, practice questions at every level of the [rubric](../resources/rubrics.md), a self-check and answers.
<!-- /workbook-link -->

## Distance and displacement

Imagine you walk from your classroom to the canteen. You go 40 m along a corridor, turn a corner, then walk another 30 m. How far have you gone? There are two different answers, and both are correct.

- **Distance** is how far you actually travelled along your path: \(40 + 30 = 70\ \text{m}\).
- **Displacement** is how far you ended up from where you started, in a straight line, **and in which direction**. Here it is 50 m (in a straight line, at an angle across the school).

<figure markdown="span">
  ![A path from start goes 40 m up, turns right and goes 30 m to the finish. A dashed straight arrow from start to finish is labelled displacement 50 m](../images/physics/motion/distance-vs-displacement.svg)
  <figcaption>Distance follows the path. Displacement is the straight arrow from start to finish.</figcaption>
</figure>

*Think of it like this:* distance is what your step counter measures. Displacement is what a bird would measure if it flew straight from where you started to where you finished.

If you walk to the canteen and then walk back to class, your distance is 140 m, but your displacement is **zero**, because you ended up where you started.

!!! misconception "Common mix-up"
    **Wrong idea:** Distance and displacement are the same thing.

    **Actually:** They are only the same when you travel in a straight line and never turn back. Displacement always includes a **direction** (for example "50 m north-east"). Distance does not.

## Speed and velocity

### Speed

**Speed** is how fast something is moving: the distance it covers in each unit of time. A car going at 60 km/h would travel 60 kilometres if it kept going for one hour.

Most objects don't travel at exactly the same speed the whole time. So we usually calculate the **average speed** for a whole trip:

\[ \text{average speed} = \dfrac{\text{distance}}{\text{time}} \qquad v = \dfrac{d}{t} \]

- \(v\) is the speed, in metres per second (**m/s**)
- \(d\) is the distance, in metres (**m**)
- \(t\) is the time, in seconds (**s**)

The speed shown on a car's speedometer at one moment is its **instantaneous speed**. It changes every time the driver speeds up or slows down.

**Solving calculation problems: the GUESS steps**

Every worked example on this page follows the same five steps:

| Step | What to do |
| --- | --- |
| **G**iven | Write down what you know, with units. |
| **U**nknown | Write down what you need to find. |
| **E**quation | Write down the formula that links them. |
| **S**ubstitute | Put your numbers into the formula. |
| **S**olve | Work it out, and include the **unit** in your answer. |

### Rearranging the speed formula

You can rearrange \(v = \dfrac{d}{t}\) to find the distance or the time:

- \(d = v \times t\) (distance = speed × time)
- \(t = \dfrac{d}{v}\) (time = distance ÷ speed)

<figure markdown="span">
  ![A formula triangle with d on top and v and t on the bottom. Covering d leaves v times t, covering v leaves d over t, covering t leaves d over v](../images/physics/motion/speed-triangle.svg)
  <figcaption>The formula triangle. Cover the quantity you want, and the triangle shows you how to find it.</figcaption>
</figure>

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/physics/formula-triangle.jpg" aria-label="Animation: covering each letter of the speed formula triangle in turn shows whether to multiply or divide.">
  <source src="../../videos/physics/formula-triangle.mp4" type="video/mp4">
  <a href="../../videos/physics/formula-triangle.mp4">Download the clip</a>
</video>

*Watch (45 s, no sound): how to use the triangle. Cover what you want, and the other two letters show you what to do.*

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/physics/rearranging-speed.jpg" aria-label="Animation: the speed formula is rearranged to find distance, then time, by doing the same thing to both sides.">
  <source src="../../videos/physics/rearranging-speed.mp4" type="video/mp4">
  <a href="../../videos/physics/rearranging-speed.mp4">Download the clip</a>
</video>

*Watch (63 s, no sound): where the distance and time versions come from. Do the same thing to both sides. Pause it whenever you like.*

???+ example "Worked examples: speed, distance and time"

    === "1. Follow: finding speed"

        A student runs 100 m in 16 s. What is their average speed?

        **Given.** The question gives a distance and a time: \(d = 100\ \text{m}\), \(t = 16\ \text{s}\).

        **Unknown.** It asks for speed, \(v\).

        **Equation.** Cover \(v\) in the triangle: \(v = \dfrac{d}{t}\)

        **Substitute.** \(v = \dfrac{100}{16}\)

        **Solve.** **\(v = 6.25\ \text{m/s}\)**

        **Does it make sense?** A walk is about 1.5 m/s and the fastest sprinters reach about 12 m/s. So 6.25 m/s is a sensible running speed.

    === "2. Less help: finding distance"

        A bus travels at 15 m/s for 40 s. How far does it go?

        - **Given:** \(v = 15\ \text{m/s}\), \(t = 40\ \text{s}\). **Unknown:** \(d\)
        - **Equation:** \(d = v \times t\)
        - **Solve:** \(d = 15 \times 40\) = **600 m**

    === "3. Your turn: finding time"

        A drone flies at 8 m/s. How long does it take to cross a 200 m oval?

        **Step 1.** What is given, and what is unknown?

        ??? success "Check step 1"
            Given: \(v = 8\ \text{m/s}\), \(d = 200\ \text{m}\). Unknown: \(t\).

        **Step 2.** Which equation do you need?

        ??? success "Check step 2"
            Cover \(t\) in the triangle: \(t = \dfrac{d}{v}\)

        **Step 3.** Substitute and solve.

        ??? success "Check step 3"
            \(t = 200 \div 8\) = **25 s**

### Converting km/h and m/s

Road speeds are given in kilometres per hour (km/h), but scientists usually work in metres per second (m/s). To convert between them, use the number **3.6**:

- km/h → m/s: **divide** by 3.6. For example, \(72\ \text{km/h} \div 3.6 = 20\ \text{m/s}\).
- m/s → km/h: **multiply** by 3.6. For example, \(10\ \text{m/s} \times 3.6 = 36\ \text{km/h}\).

*Memory hook:* m/s numbers are always the **smaller** ones, so going to m/s you divide.

### Velocity

**Velocity** is speed **in a particular direction**. "60 km/h" is a speed. "60 km/h north" is a velocity. Velocity is to speed what displacement is to distance:

\[ \text{average velocity} = \dfrac{\text{displacement}}{\text{time}} \]

Direction matters in lots of real situations. A pilot needs to know whether a 50 km/h wind is blowing towards the plane or from behind it. A runner on a 400 m track who finishes where they started has a high average **speed**, but an average **velocity** of zero.

!!! misconception "Common mix-up"
    **Wrong idea:** Speed and velocity mean the same thing.

    **Actually:** Velocity includes a direction and speed does not. A car going around a roundabout at a steady 30 km/h has a constant **speed**, but its **velocity** keeps changing, because its direction keeps changing.

!!! tip "Picture it: a sat nav"
    The number on a speedometer is a **speed**: 60 km/h. A sat nav needs more: 60 km/h *towards Newcastle*. That is a **velocity**. Turn the car around at the same speed, and the speedometer reads the same, but now you are going the wrong way. The velocity has changed.

???+ example "Worked examples: speed or velocity?"

    === "1. Follow: there and back"

        Ava swims one length of a 50 m pool and back in 80 s. Find her average speed and average velocity.

        **Step 1. Distance.** She swims 50 + 50 = 100 m.

        **Step 2. Average speed.** 100 ÷ 80 = **1.25 m/s**

        **Step 3. Displacement.** She ends where she started, so it is 0 m.

        **Step 4. Average velocity.** 0 ÷ 80 = **0 m/s**

    === "2. Less help: part of the way back"

        A dog runs 60 m east, then 20 m back west. It takes 10 s.

        - **Distance:** 60 + 20 = 80 m, so average speed = 80 ÷ 10 = **8 m/s**
        - **Displacement:** 60 − 20 = 40 m east, so average velocity = 40 ÷ 10 = **4 m/s east**

    === "3. Your turn: a delivery rider"

        A rider goes 300 m north, then 500 m south. It takes 100 s. Find the average speed and the average velocity.

        **Step 1.** Find the distance and the displacement.

        ??? success "Check step 1"
            Distance: 300 + 500 = 800 m. Displacement: 500 − 300 = 200 m **south**.

        **Step 2.** Find the average speed.

        ??? success "Check step 2"
            800 ÷ 100 = **8 m/s**

        **Step 3.** Find the average velocity.

        ??? success "Check step 3"
            200 ÷ 100 = **2 m/s south**

## Acceleration

**Acceleration** is how quickly velocity changes. An object accelerates when it:

- speeds up
- slows down (this is negative acceleration, often called **deceleration**)
- changes direction.

To calculate acceleration in a straight line:

\[ \text{acceleration} = \dfrac{\text{change in velocity}}{\text{time}} \qquad a = \dfrac{v - u}{t} \]

- \(a\) is the acceleration, in metres per second squared (**m/s²**)
- \(v\) is the **final** velocity (at the end), in m/s
- \(u\) is the **initial** velocity (at the start), in m/s
- \(t\) is the time taken, in s

*Think of it like this:* an acceleration of \(3\ \text{m/s}^2\) means the velocity goes up by 3 m/s **every second**. After 1 s it is 3 m/s faster, after 2 s it is 6 m/s faster, and so on.

???+ example "Worked examples: acceleration"

    === "1. Follow: speeding up"

        A car starts from rest and reaches 24 m/s in 8 s. What is its acceleration?

        **Given.** "From rest" means that it starts still: \(u = 0\ \text{m/s}\), \(v = 24\ \text{m/s}\), \(t = 8\ \text{s}\).

        **Unknown.** \(a\)

        **Equation.** \(a = \dfrac{v - u}{t}\)

        **Substitute.** \(a = \dfrac{24 - 0}{8}\)

        **Solve.** **\(a = 3\ \text{m/s}^2\)**. The car gets 3 m/s faster every second.

    === "2. Less help: slowing down"

        A cyclist slows from 10 m/s to 4 m/s in 3 s. What is their acceleration?

        - **Given:** \(u = 10\), \(v = 4\), \(t = 3\)
        - **Substitute:** \(a = \dfrac{4 - 10}{3} = \dfrac{-6}{3}\)
        - **Solve:** **\(a = -2\ \text{m/s}^2\)**. The minus sign means that the cyclist is **slowing down**.

    === "3. Your turn: a braking train"

        A train slows from 25 m/s to a stop in 50 s. Find its acceleration.

        **Step 1.** Which number is \(u\) and which is \(v\)?

        ??? success "Check step 1"
            \(u\) is at the start: 25 m/s. \(v\) is at the end: 0 m/s, because it stops.

        **Step 2.** Substitute. Take care with the order.

        ??? success "Check step 2"
            \(a = \dfrac{0 - 25}{50}\)

        **Step 3.** Solve, with the unit.

        ??? success "Check step 3"
            **\(a = -0.5\ \text{m/s}^2\)**. It loses 0.5 m/s every second.

!!! misconception "Common mix-up"
    **Wrong idea:** A fast object must have a big acceleration.

    **Actually:** Acceleration is about how quickly the speed **changes**, not how fast the object is going. A plane cruising at a steady 900 km/h has **zero** acceleration. A car pulling away from the lights at only 20 km/h is accelerating.

??? extension "Extension: where the 3.6 comes from"

    One kilometre is 1000 m and one hour is 3600 s. So 1 km/h is \(\dfrac{1000\ \text{m}}{3600\ \text{s}}\), which is \(\dfrac{1}{3.6}\ \text{m/s}\). That's why you divide by 3.6 to go from km/h to m/s.

## Motion diagrams

A **motion diagram** shows where an object is at equal time intervals, like a set of photos taken every second and stacked on top of each other. Each dot is one "snapshot".

<figure markdown="span">
  ![Three rows of dots. Constant speed: dots evenly spaced. Speeding up: gaps get bigger. Slowing down: gaps get smaller](../images/physics/motion/motion-diagrams.svg)
  <figcaption>The gaps between the dots show how the speed is changing.</figcaption>
</figure>

- **Even gaps:** the object moves the same distance each second, so it is at a **constant speed**.
- **Gaps getting bigger:** it moves further each second, so it is **speeding up**.
- **Gaps getting smaller:** it moves less each second, so it is **slowing down**.

In the lab, you can make motion diagrams with a ticker timer (which punches a dot on a paper tape 50 times a second), with a strobe light and a camera, or by stepping through a slow-motion video frame by frame.

!!! tip "Picture it: footprints on the beach"
    Walk along wet sand and take one step each second. When you stroll, your footprints are close together and evenly spaced. If you speed up to a run, the gaps grow. If you slow down, they shrink. A motion diagram is a line of footprints.

## Distance–time graphs

A **distance–time graph** shows how far an object has gone as time passes. Time always goes on the **x-axis** (horizontal) and distance on the **y-axis** (vertical).

<figure markdown="span">
  ![Four small distance-time graphs: a flat line for stopped, a gentle straight slope for slow steady speed, a steep straight slope for fast steady speed, and an upward curve for speeding up](../images/physics/motion/distance-time-graphs.svg)
  <figcaption>The shape of a distance–time graph tells you how the object is moving.</figcaption>
</figure>

- A **flat (horizontal) line** means the distance isn't changing, so the object is **stopped**.
- A **straight sloping line** means a **constant speed**.
- A **steeper** line means a **faster** speed.
- A **curve that gets steeper** means the object is **speeding up**. A curve that flattens out means it is slowing down.

!!! tip "Try it: Graph Matcher"
    Drive a car so that its graph matches the target. Start with the **[walkthrough](https://classroom-sims.xtattik.workers.dev/graph-matcher/){target="_blank" rel="noopener"}**, then try the five **[distance–time levels](https://classroom-sims.xtattik.workers.dev/graph-matcher/?mode=distance){target="_blank" rel="noopener"}**. The pedal sets your speed, so work out how fast each section needs to be.

### Finding speed from a distance–time graph

The **slope** (or **gradient**) of a straight distance–time graph is the speed. To find it, pick two points on the line and use:

\[ \text{speed} = \dfrac{\text{rise}}{\text{run}} = \dfrac{\text{change in distance}}{\text{change in time}} \]

<figure markdown="span">
  ![A straight line on a distance-time graph with a triangle under it. The run is 5 s and the rise is 25 m, so the speed is 25 ÷ 5 = 5 m/s](../images/physics/motion/gradient.svg)
  <figcaption>Make the triangle big. It makes your answer more accurate.</figcaption>
</figure>

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/physics/speed-from-graph.jpg" aria-label="Animation: a triangle is drawn under a distance-time line, and rise divided by run gives a speed of 5 metres per second.">
  <source src="../../videos/physics/speed-from-graph.mp4" type="video/mp4">
  <a href="../../videos/physics/speed-from-graph.mp4">Download the clip</a>
</video>

*Watch (44 s, no sound): the triangle from the figure above is built step by step, then the common trap. Pause it whenever you like.*

**Reading a whole journey**

<figure markdown="span">
  ![A distance-time graph of a walk. The line rises steadily from 0 m at 0 s to 300 m at 200 s, is flat from 200 s to 300 s, then rises steadily to 600 m at 500 s](../images/physics/motion/walk-graph.svg)
  <figcaption>A student's walk to the shops.</figcaption>
</figure>

The graph shows a student walking to the shops.

- **From 0 to 200 s:** the distance goes up from 0 to 300 m. Speed \(= \dfrac{300}{200} = 1.5\ \text{m/s}\).
- **From 200 to 300 s:** the line is flat, so the student has **stopped** (maybe waiting at a crossing).
- **From 300 to 500 s:** the distance goes up from 300 m to 600 m in 200 s. Speed \(= \dfrac{300}{200} = 1.5\ \text{m/s}\) again.
- **For the whole trip:** average speed \(= \dfrac{600}{500} = 1.2\ \text{m/s}\). This is lower than 1.5 m/s because the stop is included.

???+ example "Worked examples: gradient of a graph"

    === "1. Follow: from the start"

        A line goes from (0 s, 0 m) to (4 s, 12 m). Find the speed.

        **Step 1. Rise.** Distance goes from 0 to 12, so the rise is 12 m.

        **Step 2. Run.** Time goes from 0 to 4, so the run is 4 s.

        **Step 3. Divide.** speed = 12 ÷ 4 = **3 m/s**

    === "2. Less help: not from zero"

        A line goes from (10 s, 50 m) to (30 s, 170 m). Find the speed.

        - **The trap:** don't just divide 170 by 30. Use the *changes*.
        - **Rise:** 170 − 50 = 120 m. **Run:** 30 − 10 = 20 s
        - **Speed:** 120 ÷ 20 = **6 m/s**

    === "3. Your turn: two parts of a trip"

        A graph goes from (0 s, 0 m) to (20 s, 80 m), then to (50 s, 140 m). In which part is the object faster?

        **Step 1.** Find the speed in the first part.

        ??? success "Check step 1"
            80 ÷ 20 = 4 m/s

        **Step 2.** Find the speed in the second part.

        ??? success "Check step 2"
            Rise 140 − 80 = 60 m. Run 50 − 20 = 30 s. Speed = 2 m/s

        **Step 3.** Compare. How would you see this on the graph without calculating?

        ??? success "Check step 3"
            The first part is faster (**4 m/s**, compared with 2 m/s). Its line is **steeper**.

### Drawing your own distance–time graph

In a motion experiment, you measure the distance at regular times, record them in a results table, then plot the points. Follow the graph checklist on the [Processing](../skills/processing.md#graph-checklist) page: a title, labelled axes with units, even scales and a line of best fit. If the points make a straight line, the speed was constant.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/lrHAnr9cYdQ?rel=0" title="Distance Time Graphs (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Distance Time Graphs</strong> (FuseSchool; 3:39)</p>

## Speed–time graphs

A **speed–time graph** shows how the speed changes as time passes. It looks similar to a distance–time graph but means something different, so always **read the y-axis label first**.

<figure markdown="span">
  ![Three small speed-time graphs: a flat line for constant speed, a rising line for speeding up, a falling line for slowing down](../images/physics/motion/speed-time-graphs.svg)
  <figcaption>On a speed–time graph, a flat line means constant speed, not stopped.</figcaption>
</figure>

- A **flat line** means a **constant speed** (the speed is not changing).
- A **rising line** means the object is **speeding up** (accelerating).
- A **falling line** means it is **slowing down** (decelerating).
- A flat line **on the x-axis** (speed = 0) means the object is stopped.

<figure markdown="span">
  ![A bike ride shown on a distance-time graph and a speed-time graph. A is a steep rising line and a flat line at 6 m/s. B is a flat line at 60 m and a line at 0 m/s. C is a gentle rising line and a flat line at 3 m/s](../images/physics/motion/graph-pair.svg)
  <figcaption>The same ride. On the left, look at how steep each line is. On the right, look at how high it is.</figcaption>
</figure>

!!! misconception "Common mix-up"
    **Wrong idea:** A flat line on any motion graph means the object has stopped.

    **Actually:** A flat line on a **distance–time** graph means stopped. A flat line on a **speed–time** graph means moving at a **steady speed**. Always check the axis labels.

!!! tip "Try it: Graph Matcher"
    Now match the **[speed–time levels](https://classroom-sims.xtattik.workers.dev/graph-matcher/?mode=speed){target="_blank" rel="noopener"}**: accelerate, use no pedal, or brake. Then decide **[which graph fits](https://classroom-sims.xtattik.workers.dev/graph-matcher/?mode=which){target="_blank" rel="noopener"}** each trip, and practise the **[calculations](https://classroom-sims.xtattik.workers.dev/graph-matcher/?mode=numbers){target="_blank" rel="noopener"}**, with hints.

??? extension "Extension: more from a speed–time graph"

    - The **slope** of a speed–time graph is the **acceleration**. A steeper line means a bigger acceleration.
    - The **area under** a speed–time graph is the **distance travelled**. For a constant speed of 10 m/s for 6 s, the area is a rectangle: \(10 \times 6 = 60\ \text{m}\). For a straight line rising from 0 to 10 m/s over 6 s, the area is a triangle: \(\tfrac{1}{2} \times 6 \times 10 = 30\ \text{m}\).

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/AJF2n5RWXKE?rel=0" title="Velocity Time Graphs (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Velocity Time Graphs</strong> (FuseSchool; 3:25)</p>

## Motion in real life: stopping distance

When a driver sees danger, the car doesn't stop straight away. The **stopping distance** has two parts:

1. **Reaction distance:** the distance the car travels while the driver notices the danger and moves their foot to the brake. This is usually about 1 to 1.5 seconds, and the car is still going at full speed the whole time.
2. **Braking distance:** the distance the car travels while the brakes slow it down to a stop.

<figure markdown="span">
  ![Stacked bars: at 40 km/h, 17 m reaction plus 9 m braking makes 26 m. At 60 km/h, 25 m plus 20 m makes 45 m. At 100 km/h, 42 m plus 55 m makes 97 m](../images/physics/motion/stopping-distance.svg)
  <figcaption>Going faster makes both parts longer. Braking distance grows fastest: at 100 km/h it's about six times what it is at 40 km/h.</figcaption>
</figure>

???+ example "Worked examples: stopping distance"

    === "1. Follow: reaction distance"

        A car travels at 60 km/h. The driver takes 1.5 s to react. How far does the car go before the brakes start to work?

        **Step 1. Change to m/s.** 60 ÷ 3.6 = 16.7 m/s

        **Step 2. Use distance = speed × time.** The car is still at full speed. \(d = 16.7 \times 1.5\)

        **Step 3. Answer.** **25 m**, about five car lengths.

    === "2. Less help: using a phone"

        The same driver looks at a phone, so they take 3.0 s to react. The braking distance is 20 m. Find the stopping distance.

        - **Reaction distance:** 16.7 × 3.0 = 50 m
        - **Stopping distance:** 50 + 20 = **70 m**, compared with 45 m without the phone

    === "3. Your turn: a school zone"

        A car travels at 40 km/h. The reaction time is 1.5 s and the braking distance is 9 m. A child steps out 30 m ahead. Does the car stop in time?

        **Step 1.** Change the speed to m/s.

        ??? success "Check step 1"
            40 ÷ 3.6 = 11.1 m/s

        **Step 2.** Find the reaction distance.

        ??? success "Check step 2"
            11.1 × 1.5 = 16.7 m, about 17 m

        **Step 3.** Add the braking distance and decide.

        ??? success "Check step 3"
            17 + 9 = **26 m**. This is less than 30 m, so the car stops in time. At 60 km/h it would need 45 m.

Anything that slows reactions, such as a phone, tiredness, alcohol or drugs, makes the reaction distance longer. A higher speed makes **both** parts longer. That's the science behind school-zone speed limits.

!!! tip "Try it: Stopping Distance Lab"
    A kangaroo hops onto the road. Start with the **[walkthrough](https://classroom-sims.xtattik.workers.dev/stopping-lab/){target="_blank" rel="noopener"}**, then find the **[fastest speed that stops in time](https://classroom-sims.xtattik.workers.dev/stopping-lab/?mode=drive){target="_blank" rel="noopener"}** on dry, wet and icy roads. Next, **[predict and test](https://classroom-sims.xtattik.workers.dev/stopping-lab/?mode=predict){target="_blank" rel="noopener"}** what a phone, rain and double the speed do to each part. When you are ready, try the **[calculations](https://classroom-sims.xtattik.workers.dev/stopping-lab/?mode=numbers){target="_blank" rel="noopener"}**, with hints.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/40_kmh_School_Zone_sign_on_a_dead_end_street.jpg/960px-40_kmh_School_Zone_sign_on_a_dead_end_street.jpg" alt="A 40 km/h school zone sign beside a suburban street" width="960" height="720" loading="lazy">
  <figcaption>A school zone in Wagga Wagga, NSW. Lower speed means a much shorter stopping distance.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:40_kmh_School_Zone_sign_on_a_dead_end_street.jpg">Bidgee</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

## Test yourself

One question for each level of the topic [rubric](../resources/rubrics.md). Answer it before you open the answer. The [workbook](../resources/workbooks.md) has many more.

1. **Emerging.** Speed is [ distance ÷ time / time ÷ distance ]. Look at the walk to the shops graph above. How far has the student gone after 200 s?

    ??? success "Answer 1"
        **Distance ÷ time.** After 200 s, the student has gone **300 m**.

2. **Developing.** A cyclist rides 90 m in 15 s. Calculate the average speed, with the unit.

    ??? success "Answer 2"
        \(v = 90 \div 15\) = **6 m/s**

3. **Competent.** Draw a distance–time graph for this trip: walk 40 m in 20 s, stop for 10 s, then run 60 m in 15 s. Explain how your graph shows when you moved fastest.

    ??? success "Answer 3"
        Join these points with straight lines: (0 s, 0 m), (20 s, 40 m), (30 s, 40 m) and (45 s, 100 m). The last part is fastest, because it is the **steepest** (60 ÷ 15 = 4 m/s, compared with 2 m/s for the walk).

4. **Proficient.** A motorbike speeds up at 4 m/s² for 5 s. It started at 36 km/h. Find its final speed in m/s and in km/h.

    ??? success "Answer 4"
        36 km/h ÷ 3.6 = 10 m/s. The speed goes up by 4 × 5 = 20 m/s. Final speed = 10 + 20 = **30 m/s**, which is 30 × 3.6 = **108 km/h**.

5. **Mastery.** A car travels 60 km at 60 km/h, then 60 km at 100 km/h. A student says that the average speed is 80 km/h. Evaluate this claim.

    ??? success "Answer 5"
        The claim is **wrong**. Average speed is total distance ÷ total time. The first part takes 60 ÷ 60 = 1.0 h and the second takes 60 ÷ 100 = 0.6 h. So the average is 120 ÷ 1.6 = **75 km/h**. It is less than 80, because the car spends more *time* at the slower speed.

## Key words

| Term | Meaning |
| --- | --- |
| Distance | How far an object actually travels along its path. It has no direction. |
| Displacement | How far an object ends up from its starting point, in a straight line, with a direction. |
| Speed | How fast an object moves: the distance travelled per unit of time. |
| Average speed | The total distance divided by the total time for a trip. |
| Instantaneous speed | The speed at one particular moment, such as a speedometer reading. |
| Velocity | Speed in a particular direction. |
| Acceleration | How quickly velocity changes, measured in m/s². |
| Deceleration | Slowing down; a negative acceleration. |
| Initial velocity (\(u\)) | The velocity at the start of the time being measured. |
| Final velocity (\(v\)) | The velocity at the end of the time being measured. |
| Motion diagram | A diagram showing an object's position at equal time intervals. |
| Distance–time graph | A graph of distance (y-axis) against time (x-axis). Its slope is the speed. |
| Gradient (slope) | How steep a line on a graph is: rise divided by run. |
| Rise and run | On a graph, the rise is the change up the y-axis. The run is the change along the x-axis. |
| Speed–time graph | A graph of speed (y-axis) against time (x-axis). |
| Stopping distance | Reaction distance plus braking distance. |

## Explore more

- 🖥️ PhET: [The Moving Man](https://phet.colorado.edu/en/simulations/moving-man) (move the man and watch his position, velocity and acceleration graphs draw themselves)
