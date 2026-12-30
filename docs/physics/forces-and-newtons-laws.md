# Forces and Newton's laws

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Waves and motion** (SC5-WAM-02)

    - [Investigate the relationship between force, mass and acceleration](#investigating-force-mass-and-acceleration) *(practical)*
    - [Investigate applications of Newton's laws](#newtons-laws-in-real-life-car-safety)
    - [Find the net force in one dimension with vectors](#net-force)
    - [Use graphs and formulas (v = d/t, a = Δv/t, F = ma) to relate the motion quantities](#newtons-second-law-f-ma)

    Points marked *practical* need a class activity too. This page has the background.

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**An object's motion only changes when an unbalanced (net) force acts on it. Newton's three laws of motion describe exactly how forces and motion are linked.** They explain everything from why you lurch forward when a bus brakes to how rockets fly.

!!! info "Before you start"
    - A **force** is a push or a pull. It is measured in **newtons (N)**.
    - Forces can be **balanced** (they cancel out) or **unbalanced** (one side wins). Revise this on the Stage 4 [Forces](https://stage-4-science-help.xtattik.workers.dev/physics/forces/) page if you need to.
    - **Mass** is how much matter is in an object, in kilograms (kg). **Weight** is the force of gravity on that mass.
    - **Acceleration** is how quickly velocity changes, in m/s² (see [Motion](motion.md#acceleration)).

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Workbook: Motion and Newton's laws"
    Make your own notes as you read. The [printable workbook (PDF)](../files/workbooks/motion-and-forces.pdf) has note scaffolds, practice questions at every level of the [rubric](../resources/rubrics.md), a self-check and answers.
<!-- /workbook-link -->

## Forces have size and direction

A force always has two parts: **how big** it is (its size, or **magnitude**) and **which way** it acts (its **direction**). Quantities like this are called **vectors**. We draw a force as an **arrow**:

- the **length** of the arrow shows how big the force is
- the **arrowhead** shows its direction
- the arrow starts from the object the force acts on.

A **force diagram** shows all the forces acting on one object. Draw the object as a simple box or dot and add an arrow for each force, labelled with its name and size.

*Think of it like this:* a force diagram is like a tug of war seen from above. Each arrow is a team pulling. The longer arrow is the stronger team.

## Net force

When several forces act on an object, we add them up to find the **net force** (also called the **resultant force**). The net force is the one overall force that has the same effect as all the forces together.

For forces in a straight line (one dimension):

1. Pick one direction to be **positive** (usually right or up). The opposite direction is **negative**.
2. Add the forces, giving each one its sign.
3. The answer's size is the net force. Its sign tells you the direction.

<figure markdown="span">
  ![Three examples. Two pushes of 30 N and 20 N to the right give a net force of 50 N right. A 50 N push right and a 20 N friction left give 30 N right. 40 N right and 40 N left give zero net force](../images/physics/forces-and-newtons-laws/net-force.svg)
  <figcaption>Forces in the same direction add. Forces in opposite directions subtract.</figcaption>
</figure>

???+ example "Worked examples: net force"

    === "1. Follow: opposite directions"

        A student pushes a trolley to the right with 80 N. Friction acts to the left with 30 N. What is the net force?

        **Step 1. Draw it.** Draw a box with a long arrow to the right and a shorter arrow to the left.

        **Step 2. Choose a positive direction.** Right is positive: +80 N. Left is negative: −30 N.

        **Step 3. Add.** 80 + (−30) = 50 N

        **Step 4. Give the direction.** The answer is positive, so the net force is **50 N to the right**.

    === "2. Less help: three forces"

        Two people push a car right with 200 N and 250 N. Friction is 300 N to the left.

        - **Add with signs:** 200 + 250 − 300 = 150
        - **Net force:** **150 N to the right**

    === "3. Your turn: a lift"

        A cable pulls a lift up with 9000 N. The weight of the lift is 9500 N. Find the net force.

        **Step 1.** Choose a positive direction and write each force with its sign.

        ??? success "Check step 1"
            Up is positive: +9000 N and −9500 N.

        **Step 2.** Add them.

        ??? success "Check step 2"
            9000 − 9500 = −500 N

        **Step 3.** What does the minus sign mean?

        ??? success "Check step 3"
            The net force is **500 N down**. The lift could be starting to move down, or slowing down on its way up.

If the net force is **zero**, the forces are **balanced** and the motion doesn't change. If the net force is **not zero**, the forces are **unbalanced** and the object will speed up, slow down or change direction.

<figure markdown="span">
  ![A car with four force arrows: driving force 3000 N forwards, air resistance and friction 1000 N backwards, weight 12 000 N down and support force 12 000 N up. Net force is 2000 N forwards](../images/physics/forces-and-newtons-laws/car-forces.svg)
  <figcaption>A free-body diagram. The up and down forces are balanced; the forwards and backwards forces are not, so the car speeds up.</figcaption>
</figure>

!!! tip "Try it: Push and Pull Lab"
    [![People pushing a crate from both sides, with force arrows and a speed graph](../images/sims/push.jpg){ .sim-shot loading=lazy }](https://classroom-sims.xtattik.workers.dev/push-pull/){target="_blank" rel="noopener"}

    [Explore virtually (opens in a new tab)](https://classroom-sims.xtattik.workers.dev/push-pull/){ .md-button target="_blank" rel="noopener" }

    Add people pushing on each side of a crate. Watch what it does when the forces are balanced and when they are not.

    Another option: [PhET's Forces and Motion: Basics](https://phet.colorado.edu/sims/html/forces-and-motion-basics/latest/forces-and-motion-basics_all.html){target="_blank" rel="noopener"}.

??? extension "Extension: forces at an angle, and forces that turn"
    On this page, forces act along one line. Real forces often point in different directions, and some make things turn. You will study both in Stage 6 Physics.

    In the **[Vectors and Torque Lab](https://classroom-sims.xtattik.workers.dev/vectors-torque/){target="_blank" rel="noopener"}**, you can:

    - [steer a ship with two tugboats](https://classroom-sims.xtattik.workers.dev/vectors-torque/?mode=tugs){target="_blank" rel="noopener"}. Why can 300 and 400 make 500?
    - [draw every force on an object](https://classroom-sims.xtattik.workers.dev/vectors-torque/?mode=body){target="_blank" rel="noopener"}, from a book on a table to a box on a ramp. This is good practice for this page too.
    - [turn a bolt](https://classroom-sims.xtattik.workers.dev/vectors-torque/?mode=turn){target="_blank" rel="noopener"} and [balance a seesaw or a crane](https://classroom-sims.xtattik.workers.dev/vectors-torque/?mode=balance){target="_blank" rel="noopener"}. How far from the pivot you push matters as much as how hard.

## Newton's first law: things keep doing what they're doing

> An object stays still, or keeps moving at a constant speed in a straight line, unless a net force acts on it.

This tendency to keep doing the same thing is called **inertia**. The more mass an object has, the more inertia it has, and the harder it is to start, stop or turn.

!!! tip "Picture it: a drink in the car"
    Put a full cup on the dashboard of a parked car. When the car takes off, the cup seems to slide *backwards*. It doesn't. The cup tries to stay where it is, and the car moves forwards underneath it. When the car brakes, the cup keeps going forwards. Inertia works on you in the same way.

**Examples of the first law**

- When a bus brakes suddenly, your body keeps moving forwards, so you lurch forward. Seatbelts give the net force that stops you.
- A hockey puck slides a long way on ice, because there's very little friction to slow it down.
- In space, far from planets, a spacecraft can coast for years with its engines off, because nothing slows it down.

!!! misconception "Common mix-up"
    **Wrong idea:** Moving objects need a force to keep them moving.

    **Actually:** They only seem to on Earth because friction and air resistance slow them down. With no net force, a moving object keeps moving at the same speed forever. A force is needed to **change** motion, not to keep it going.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/2nUuvm5H12Q?rel=0" title="Newton's First Law (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Newton's First Law</strong> (FuseSchool; 5:34)</p>

## Newton's second law: F = ma

> The acceleration of an object depends on the net force on it and its mass.

- A **bigger force** gives a **bigger acceleration**. Kick a ball harder and it speeds up more.
- A **bigger mass** gives a **smaller acceleration** for the same force. Pushing an empty trolley is easier than pushing a full one.

!!! tip "Picture it: shopping trolleys"
    - **Same trolley, bigger push:** it speeds up more. Double the force gives double the acceleration.
    - **Same push, fuller trolley:** it speeds up less. Double the mass gives *half* the acceleration, because the same push has to be shared by twice as much stuff.

The formula is:

\[ \text{force} = \text{mass} \times \text{acceleration} \qquad F = ma \]

- \(F\) is the **net** force, in newtons (**N**)
- \(m\) is the mass, in kilograms (**kg**)
- \(a\) is the acceleration, in metres per second squared (**m/s²**)

So 1 newton is the force that gives a 1 kg mass an acceleration of 1 m/s².

You can rearrange it with a formula triangle, just like the speed formula: \(a = \dfrac{F}{m}\) and \(m = \dfrac{F}{a}\).

???+ example "Worked examples: F = ma"

    === "1. Follow: finding the force"

        What net force accelerates a 1200 kg car at 2 m/s²?

        **Given.** \(m = 1200\ \text{kg}\), \(a = 2\ \text{m/s}^2\)

        **Unknown.** \(F\)

        **Equation.** \(F = ma\)

        **Substitute.** \(F = 1200 \times 2\)

        **Solve.** **\(F = 2400\ \text{N}\)**

    === "2. Less help: finding the acceleration"

        A 50 kg skateboarder is pushed with a net force of 100 N. What is their acceleration?

        - **Equation:** \(a = \dfrac{F}{m}\)
        - **Solve:** \(a = 100 \div 50\) = **2 m/s²**

    === "3. Your turn: net force first"

        A 2 kg box is pulled right with 14 N. Friction pulls left with 4 N. What is its acceleration?

        **Step 1.** \(F\) must be the net force. Find it first.

        ??? success "Check step 1"
            14 − 4 = 10 N to the right

        **Step 2.** Which form of the equation do you need?

        ??? success "Check step 2"
            \(a = \dfrac{F}{m}\)

        **Step 3.** Substitute and solve.

        ??? success "Check step 3"
            \(a = 10 \div 2\) = **5 m/s² to the right**

!!! misconception "Common mix-up"
    **Wrong idea:** Use the biggest force in \(F = ma\).

    **Actually:** \(F\) is always the **net** force. Work out the net force first, then use it.

### Investigating force, mass and acceleration

A common experiment uses a trolley on a flat track, pulled by a string over a pulley with hanging masses. Light gates, a data logger, a ticker timer or slow-motion video measure the acceleration.

- To test **force**: keep the trolley's mass the same and change the hanging mass (the pulling force). More force gives more acceleration.
- To test **mass**: keep the pulling force the same and add masses to the trolley. More mass gives less acceleration.

<figure markdown="span">
  ![A trolley on a track is pulled by a hanging mass on a string. A graph of force and acceleration is a straight line up from zero. A graph of mass and acceleration curves down](../images/physics/forces-and-newtons-laws/trolley.svg)
  <figcaption>The set-up, and the two graphs you should get.</figcaption>
</figure>

**Reading the results.** This class kept the trolley at 1.0 kg and changed the force.

| Net force (N) | 1.0 | 2.0 | 3.0 | 4.0 |
| --- | --- | --- | --- | --- |
| Acceleration (m/s²) | 0.9 | 2.1 | 2.9 | 4.0 |

When the force doubles from 1.0 to 2.0 N, the acceleration about doubles, from 0.9 to 2.1 m/s². The points lie close to a straight line through zero. So acceleration is **directly proportional** to net force. If you divide force by acceleration each time, you get about 1.0, which is the mass in kilograms. That matches \(F = ma\).

Only change one variable at a time, and repeat each trial (see [Planning](../skills/planning.md)).

### Weight is a force too

**Weight** is the force of gravity on a mass. It is \(F = ma\) where the acceleration is due to gravity, \(g\). On Earth, \(g\) is about \(9.8\ \text{m/s}^2\):

\[ W = mg \]

A 60 kg student has a weight of \(60 \times 9.8 = 588\ \text{N}\) on Earth. On the Moon, where \(g\) is about \(1.6\ \text{m/s}^2\), their weight is only about 96 N, but their mass is still 60 kg.

!!! tip "Try it: Gravity Lab"
    Need to revise mass and weight? **[Weigh a bag of rice on ten worlds](https://classroom-sims.xtattik.workers.dev/gravity-lab/?mode=weigh){target="_blank" rel="noopener"}**, then practise some **[weight sums](https://classroom-sims.xtattik.workers.dev/gravity-lab/?mode=sums){target="_blank" rel="noopener"}**. You can also **[drop a hammer and a feather on the Moon](https://classroom-sims.xtattik.workers.dev/gravity-lab/?mode=predict){target="_blank" rel="noopener"}**.

??? info "Why does a heavy ball fall at the same rate as a light one?"
    Gravity pulls harder on the heavy ball. But the heavy ball is also harder to speed up, because it has more mass. The two effects match exactly.

    - 1 kg ball: weight 9.8 N, so \(a = 9.8 \div 1 = 9.8\ \text{m/s}^2\)
    - 5 kg ball: weight 49 N, so \(a = 49 \div 5 = 9.8\ \text{m/s}^2\)

    A feather falls slowly only because air resistance is large compared with its tiny weight. On the Moon, with no air, a hammer and a feather land together. Astronaut David Scott showed this in 1971.

### Falling with air resistance

A skydiver's weight stays the same, but air resistance grows as they go faster. So the net force keeps changing.

<figure markdown="span">
  ![Four stages of a skydive with force arrows, and a speed-time graph. 1: only weight, speeding up quickly. 2: some air resistance, speeding up less. 3: equal arrows, steady speed. 4: parachute open, air resistance bigger than weight, slowing down to a new steady speed](../images/physics/forces-and-newtons-laws/skydiver.svg)
  <figcaption>Compare the two arrows in each stage. The longer one wins.</figcaption>
</figure>

1. **Just jumped:** almost no air resistance, so the net force is large and down. The skydiver speeds up quickly.
2. **Falling faster:** air resistance has grown, so the net force is smaller. They still speed up, but less each second.
3. **Terminal velocity:** air resistance equals weight. The net force is zero, so the speed is steady (first law).
4. **Parachute opens:** air resistance is suddenly much bigger than weight. The net force is up, so they slow down, until the forces are equal again at a lower speed.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c9/Cernan_Jump_Salutes_Flag_-_GPN-2000-001273.jpg/960px-Cernan_Jump_Salutes_Flag_-_GPN-2000-001273.jpg" alt="An astronaut in a white spacesuit standing beside a flag on the grey surface of the Moon" width="960" height="960" loading="lazy">
  <figcaption>Apollo 17 astronaut Eugene Cernan on the Moon. His mass was the same as on Earth, but his weight was about one-sixth.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Cernan_Jump_Salutes_Flag_-_GPN-2000-001273.jpg">NASA / Harrison H. Schmitt</a>, Public domain, via Wikimedia Commons</span></figcaption>
</figure>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/0efXaBr_JcU?rel=0" title="Newton's Second Law (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Newton's Second Law</strong> (FuseSchool; 4:47)</p>

??? extension "Extension: gravity and curved paths"
    Gravity pulls every object towards every other object, and the pull gets weaker the further apart they are. A moving object that is pulled sideways by gravity follows a **curved path**. If it is going just fast enough, it keeps falling around a planet without ever hitting it. That is an **orbit**.

    Play **[Gravity Wars](https://gravity-wars.xtattik.workers.dev/gravity-wars.html){target="_blank" rel="noopener"}** with a partner. Choose an angle and launch speed, then watch the planets' gravity bend, slingshot or orbit your shot.

## Newton's third law: forces come in pairs

> When object A pushes on object B, object B pushes back on object A with a force that is equal in size and opposite in direction.

You may have heard this as "every action has an equal and opposite reaction". The two forces are called an **action–reaction pair**.

<figure markdown="span">
  ![Three force pairs. A swimmer pushes the water backwards and the water pushes the swimmer forwards. A rocket pushes exhaust gas down and the gas pushes the rocket up. A person pushes on a wall and the wall pushes back on the person](../images/physics/forces-and-newtons-laws/third-law-pairs.svg)
  <figcaption>The two forces in a pair are the same size, point opposite ways, and act on different objects.</figcaption>
</figure>

**Examples of the third law**

- **Walking:** your foot pushes backwards on the ground, and the ground pushes you forwards.
- **Rockets:** the engine pushes hot gas downwards, and the gas pushes the rocket upwards. This works even in space, because the rocket pushes on its own exhaust, not on the air.
- **Swimming:** your hands push water backwards, and the water pushes you forwards.

!!! tip "Picture it: two people on skateboards"
    Two friends on skateboards face each other, palms together. Only one of them pushes, but *both* roll backwards. You can't push someone without being pushed back. If one friend is much heavier, both feel the same size force, but the heavier one rolls away more slowly, because \(a = F \div m\).

**To name the other half of a pair,** swap the two objects and turn the arrow around. *The foot pushes the ground backwards* becomes *the ground pushes the foot forwards*.

!!! misconception "Common mix-up"
    **Wrong idea:** The action and reaction forces cancel out, so nothing can ever move.

    **Actually:** The two forces act on **different objects**, so they don't cancel. When you push off a wall on a skateboard, the wall's force acts on **you** and makes you move. Your force acts on the **wall**, which is fixed to the building.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/72/2016_Falcon_9_at_Vandenberg_Air_Force_Base.jpg/960px-2016_Falcon_9_at_Vandenberg_Air_Force_Base.jpg" alt="A tall white rocket standing upright on its launch pad by the sea" width="960" height="640" loading="lazy">
  <figcaption>A rocket pushes hot gas down; the gas pushes the rocket up. That's Newton's third law.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:2016_Falcon_9_at_Vandenberg_Air_Force_Base.jpg">SpaceX</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>, via Wikimedia Commons</span></figcaption>
</figure>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/eU3ULRgS8Vk?rel=0" title="Newton's Third Law (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Newton's Third Law</strong> (FuseSchool; 4:48)</p>

## Which law is it?

| Ask yourself… | If yes, use… |
| --- | --- |
| Is something staying still, or keeping the same speed and direction? | First law |
| Is something speeding up, slowing down or turning? Do I need a number? | Second law |
| Are two objects pushing or pulling on each other? | Third law |

Many situations use more than one. A rocket is pushed up by its gas (third law), and the size of its acceleration depends on the net force and its mass (second law).

## Newton's laws in real life: car safety

!!! tip "Try it: Stopping Distance Lab"
    What stops a car? In **[Forces on the car](https://classroom-sims.xtattik.workers.dev/stopping-lab/?mode=forces){target="_blank" rel="noopener"}**, choose the forces for five moments of a trip and see what they would do to its speed. Then **[predict](https://classroom-sims.xtattik.workers.dev/stopping-lab/?mode=predict){target="_blank" rel="noopener"}** what happens when the same friction force has to stop a car and a trailer, and use Newton's laws to make **[safer roads](https://classroom-sims.xtattik.workers.dev/stopping-lab/?mode=safer){target="_blank" rel="noopener"}**.

Car safety features are designed around Newton's laws.

- **Seatbelts** (first law): in a crash the car stops, but your body keeps moving. The seatbelt supplies the force that stops you, instead of the dashboard or windscreen.
- **Crumple zones and airbags** (second law): they make the stop take longer. If the change in velocity happens over a longer time, the deceleration is smaller, so by \(F = ma\) the force on the people inside is smaller.
- **Headrests** (first law): in a rear-end crash, the car is pushed forward suddenly. Your head would stay behind and snap backwards without the headrest pushing it forward with the rest of you.

!!! tip "Try it: Crash Lab"
    Crash a trolley and a dummy in slow motion. Start with the **[walkthrough](https://classroom-sims.xtattik.workers.dev/crash-lab/){target="_blank" rel="noopener"}**, then switch the seatbelt and crumple zone on and off in the **[crash tests](https://classroom-sims.xtattik.workers.dev/crash-lab/?mode=crash){target="_blank" rel="noopener"}** and compare the force on the dummy. Does a crumple zone help if you aren't wearing a belt? **[Predict and test](https://classroom-sims.xtattik.workers.dev/crash-lab/?mode=predict){target="_blank" rel="noopener"}** it. When you are ready, try the **[calculations](https://classroom-sims.xtattik.workers.dev/crash-lab/?mode=numbers){target="_blank" rel="noopener"}** or improve some **[real designs](https://classroom-sims.xtattik.workers.dev/crash-lab/?mode=design){target="_blank" rel="noopener"}**.

???+ example "Worked examples: why airbags work"

    === "1. Follow: without an airbag"

        In a crash, a 5 kg head moving at 15 m/s hits the dashboard and stops in 0.01 s. What force acts on it?

        **Step 1. Find the acceleration.** \(a = \dfrac{0 - 15}{0.01}\) = −1500 m/s²

        **Step 2. Use \(F = ma\).** \(F = 5 \times 1500\)

        **Step 3. Answer.** **7500 N**. That is like the weight of a small car, on your head.

    === "2. Less help: with an airbag"

        The airbag makes the stop last 0.10 s, which is 10 times longer.

        - **Acceleration:** 15 ÷ 0.10 = 150 m/s²
        - **Force:** 5 × 150 = **750 N**, which is 10 times smaller

    === "3. Your turn: a bike helmet"

        A 5 kg head hits the ground at 6 m/s. The foam in a helmet crushes, so the stop takes 0.012 s, not 0.002 s. Compare the forces.

        **Step 1.** Find the acceleration and force without the helmet.

        ??? success "Check step 1"
            6 ÷ 0.002 = 3000 m/s². \(F = 5 \times 3000\) = **15 000 N**

        **Step 2.** Find them with the helmet.

        ??? success "Check step 2"
            6 ÷ 0.012 = 500 m/s². \(F = 5 \times 500\) = **2500 N**

        **Step 3.** Compare the two.

        ??? success "Check step 3"
            The stop takes 6 times longer, so the force is **6 times smaller**.

??? extension "Extension: momentum"

    **Momentum** is mass × velocity (\(p = mv\)), measured in kg m/s. A heavy truck and a fast bullet both have a lot of momentum. Newton actually wrote his second law in terms of momentum: the net force equals how quickly the momentum changes. This is why airbags work: stopping your momentum over a longer time needs a smaller force.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/f/f7/Crash-test-with-airbag-and-safty-belt.jpg/960px-Crash-test-with-airbag-and-safty-belt.jpg" alt="Crash test dummies inside a car after a crash test, with airbags inflated" width="960" height="652" loading="lazy">
  <figcaption>A 40 km/h crash test by Transport for NSW. Seatbelts and airbags slow the dummies down more gently.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Crash-test-with-airbag-and-safty-belt.jpg">Transport for NSW</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

## Test yourself

One question for each level of the topic [rubric](../resources/rubrics.md). Answer it before you open the answer. The [workbook](../resources/workbooks.md) has many more.

1. **Emerging.** A book is pushed across a desk to the right. Draw a box for the book, with an arrow for the push and an arrow for friction.

    ??? success "Answer 1"
        The push arrow points **right**. The friction arrow points **left**, against the motion.

2. **Developing.** Two teams pull a rope. Team A pulls left with 700 N and Team B pulls right with 640 N. Find the net force.

    ??? success "Answer 2"
        700 − 640 = **60 N to the left**. Team A wins.

3. **Competent.** Explain how a rocket can speed up in space, where there is no air to push on. Name the law you use.

    ??? success "Answer 3"
        **Third law.** The engine pushes hot gas backwards, and the gas pushes the rocket forwards with an equal and opposite force. The rocket pushes on its own gas, so it doesn't need air.

4. **Proficient.** A 1500 kg car has a driving force of 4000 N and a total friction of 1000 N. Find its acceleration. Then explain what happens to the acceleration if the car carries 500 kg more.

    ??? success "Answer 4"
        Net force = 4000 − 1000 = 3000 N. \(a = 3000 \div 1500\) = **2 m/s²**. With 2000 kg, \(a = 3000 \div 2000\) = **1.5 m/s²**. The same force has more mass to move, so the acceleration is smaller.

5. **Mastery.** An elastic bungee cord is safer than a rope of the same length. Use Newton's laws and a calculation to justify this. (A 60 kg jumper is falling at 20 m/s. A rope stops them in 0.1 s and a bungee cord in 2 s.)

    ??? success "Answer 5"
        Rope: \(a = 20 \div 0.1\) = 200 m/s², so net force = 60 × 200 = **12 000 N**. Bungee: \(a = 20 \div 2\) = 10 m/s², so net force = 60 × 10 = **600 N**. The bungee stretches, so the stop takes 20 times longer and the net force is 20 times smaller. (In both cases the cord must also hold up the jumper's weight of about 590 N, so the total pull is a little larger.)

## Key words

| Term | Meaning |
| --- | --- |
| Force | A push or a pull, measured in newtons (N). |
| Vector | A quantity with both size and direction, such as force, displacement or velocity. |
| Force diagram | A diagram showing all the forces on one object as labelled arrows. |
| Net force | The overall force when all the forces on an object are added together, taking direction into account. Also called the resultant force. |
| Balanced forces | Forces that add to a net force of zero, so the motion does not change. |
| Unbalanced forces | Forces with a net force that is not zero, so the motion changes. |
| Inertia | The tendency of an object to keep doing what it is doing. More mass means more inertia. |
| Newton's first law | An object stays still or keeps moving at a constant velocity unless a net force acts on it. |
| Newton's second law | The net force equals mass times acceleration (\(F = ma\)). |
| Newton's third law | When A pushes on B, B pushes on A with an equal and opposite force. |
| Weight | The force of gravity on a mass (\(W = mg\)), measured in newtons. |
| Terminal velocity | The steady speed of a falling object when air resistance is equal to its weight. |
| Action–reaction pair | The two equal and opposite forces in Newton's third law. They act on different objects. |

## Explore more

- 🖥️ PhET: [Forces and Motion: Basics](https://phet.colorado.edu/en/simulations/forces-and-motion-basics) (tug of war, net force, friction and acceleration)
- 🖥️ Interactive: [Gravity Wars](https://gravity-wars.xtattik.workers.dev/gravity-wars.html){target="_blank" rel="noopener"} (extension). Launch shots between planets and watch gravity curve them.
- 🖥️ Interactive: [Bridge Builder](https://bridge-builder-web.xtattik.workers.dev/Bridge%20Builder.html){target="_blank" rel="noopener"}. Build a bridge, run a train over it and see which parts are pulled (tension) or squashed (compression).
