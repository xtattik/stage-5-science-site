# Motion

**Motion is described by how far something travels, how long it takes and which direction it goes. From those, we can work out its speed, its velocity and its acceleration.** Scientists use a few exact words and three simple formulas to do this, and graphs to show it.

!!! info "Before you start"
    - Distance is measured in **metres (m)** and time in **seconds (s)**.
    - A **force** can make an object speed up, slow down or change direction (see [Forces and Newton's laws](forces-and-newtons-laws.md)).
    - You can draw a line graph with the **independent variable** on the x-axis (see [Processing](../skills/processing.md#graphing)).
    - You can substitute numbers into a formula and work it out on a calculator.

<!-- Syllabus points covered (codes from specs/stage-5-syllabus-map.md):
  WAM-18 distance, time, speed, displacement, velocity
  WAM-19 motion diagrams
  WAM-20 distance-time graphs
  WAM-24 formulas v = d/t and a = (v - u)/t (F = ma is on the Forces and Newton's laws page) -->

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

**Worked example 1: finding speed**

A student runs 100 m in 16 s. What is their average speed?

- **Given:** \(d = 100\ \text{m}\), \(t = 16\ \text{s}\)
- **Unknown:** \(v\)
- **Equation:** \(v = \dfrac{d}{t}\)
- **Substitute:** \(v = \dfrac{100}{16}\)
- **Solve:** **\(v = 6.25\ \text{m/s}\)**

### Rearranging the speed formula

You can rearrange \(v = \dfrac{d}{t}\) to find the distance or the time:

- \(d = v \times t\) (distance = speed × time)
- \(t = \dfrac{d}{v}\) (time = distance ÷ speed)

<figure markdown="span">
  ![A formula triangle with d on top and v and t on the bottom. Covering d leaves v times t, covering v leaves d over t, covering t leaves d over v](../images/physics/motion/speed-triangle.svg)
  <figcaption>The formula triangle. Cover the quantity you want, and the triangle shows you how to find it.</figcaption>
</figure>

**Worked example 2: finding distance**

A bus travels at 15 m/s for 40 s. How far does it go?

- **Given:** \(v = 15\ \text{m/s}\), \(t = 40\ \text{s}\)
- **Unknown:** \(d\)
- **Equation:** \(d = v \times t\)
- **Substitute:** \(d = 15 \times 40\)
- **Solve:** **\(d = 600\ \text{m}\)**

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

**Worked example 3: speeding up**

A car starts from rest and reaches 24 m/s in 8 s. What is its acceleration?

- **Given:** \(u = 0\ \text{m/s}\) ("from rest" means starting still), \(v = 24\ \text{m/s}\), \(t = 8\ \text{s}\)
- **Unknown:** \(a\)
- **Equation:** \(a = \dfrac{v - u}{t}\)
- **Substitute:** \(a = \dfrac{24 - 0}{8}\)
- **Solve:** **\(a = 3\ \text{m/s}^2\)**

**Worked example 4: slowing down**

A cyclist slows from 10 m/s to 4 m/s in 3 s. What is their acceleration?

- **Given:** \(u = 10\ \text{m/s}\), \(v = 4\ \text{m/s}\), \(t = 3\ \text{s}\)
- **Unknown:** \(a\)
- **Equation:** \(a = \dfrac{v - u}{t}\)
- **Substitute:** \(a = \dfrac{4 - 10}{3} = \dfrac{-6}{3}\)
- **Solve:** **\(a = -2\ \text{m/s}^2\)**

The minus sign tells you the cyclist is **slowing down**.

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

### Finding speed from a distance–time graph

The **slope** (or **gradient**) of a straight distance–time graph is the speed. To find it, pick two points on the line and use:

\[ \text{speed} = \dfrac{\text{rise}}{\text{run}} = \dfrac{\text{change in distance}}{\text{change in time}} \]

**Worked example 5: reading a graph**

<figure markdown="span">
  ![A distance-time graph of a walk. The line rises steadily from 0 m at 0 s to 300 m at 200 s, is flat from 200 s to 300 s, then rises steadily to 600 m at 500 s](../images/physics/motion/walk-graph.svg)
  <figcaption>A student's walk to the shops.</figcaption>
</figure>

The graph shows a student walking to the shops.

- **From 0 to 200 s:** the distance goes up from 0 to 300 m. Speed \(= \dfrac{300}{200} = 1.5\ \text{m/s}\).
- **From 200 to 300 s:** the line is flat, so the student has **stopped** (maybe waiting at a crossing).
- **From 300 to 500 s:** the distance goes up from 300 m to 600 m in 200 s. Speed \(= \dfrac{300}{200} = 1.5\ \text{m/s}\) again.
- **For the whole trip:** average speed \(= \dfrac{600}{500} = 1.2\ \text{m/s}\). This is lower than 1.5 m/s because the stop is included.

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

!!! misconception "Common mix-up"
    **Wrong idea:** A flat line on any motion graph means the object has stopped.

    **Actually:** A flat line on a **distance–time** graph means stopped. A flat line on a **speed–time** graph means moving at a **steady speed**. Always check the axis labels.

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

**Worked example 6: reaction distance**

A car is travelling at 60 km/h. The driver's reaction time is 1.5 s. How far does the car travel before the brakes even start working?

- **Given:** \(v = 60\ \text{km/h} \div 3.6 = 16.7\ \text{m/s}\), \(t = 1.5\ \text{s}\)
- **Unknown:** \(d\)
- **Equation:** \(d = v \times t\)
- **Substitute:** \(d = 16.7 \times 1.5\)
- **Solve:** **\(d = 25\ \text{m}\)** (about five car lengths)

Anything that slows reactions, such as a phone, tiredness, alcohol or drugs, makes the reaction distance longer. A higher speed makes **both** parts longer. That's the science behind school-zone speed limits.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/40_kmh_School_Zone_sign_on_a_dead_end_street.jpg/960px-40_kmh_School_Zone_sign_on_a_dead_end_street.jpg" alt="A 40 km/h school zone sign beside a suburban street" width="960" height="720" loading="lazy">
  <figcaption>A school zone in Wagga Wagga, NSW. Lower speed means a much shorter stopping distance.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:40_kmh_School_Zone_sign_on_a_dead_end_street.jpg">Bidgee</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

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
| Speed–time graph | A graph of speed (y-axis) against time (x-axis). |
| Stopping distance | Reaction distance plus braking distance. |

## Explore more

- 🖥️ PhET: [The Moving Man](https://phet.colorado.edu/en/simulations/moving-man) (move the man and watch his position, velocity and acceleration graphs draw themselves)
