# Forces and Newton's laws

**An object's motion only changes when an unbalanced (net) force acts on it. Newton's three laws of motion describe exactly how forces and motion are linked.** They explain everything from why you lurch forward when a bus brakes to how rockets fly.

!!! info "Before you start"
    - A **force** is a push or a pull. It is measured in **newtons (N)**.
    - Forces can be **balanced** (they cancel out) or **unbalanced** (one side wins). Revise this on the Stage 4 [Forces](https://stage-4-science-help.xtattik.workers.dev/physics/forces/) page if you need to.
    - **Mass** is how much matter is in an object, in kilograms (kg). **Weight** is the force of gravity on that mass.
    - **Acceleration** is how quickly velocity changes, in m/s² (see [Motion](motion.md#acceleration)).

<!-- Syllabus points covered (codes from specs/stage-5-syllabus-map.md):
  WAM-21 relationship between force, mass and acceleration
  WAM-22 applications of Newton's laws
  WAM-23 net force in one dimension (vector analysis)
  WAM-24 F = ma (v = d/t and a = (v - u)/t are on the Motion page) -->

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

**Worked example 1: finding the net force**

A student pushes a trolley to the right with a force of 80 N. Friction acts to the left with a force of 30 N. What is the net force?

- Right is positive: \(+80\ \text{N}\). Left is negative: \(-30\ \text{N}\).
- Net force \(= 80 + (-30) = 50\ \text{N}\)
- The answer is positive, so the net force is **50 N to the right**.

If the net force is **zero**, the forces are **balanced** and the motion doesn't change. If the net force is **not zero**, the forces are **unbalanced** and the object will speed up, slow down or change direction.

<figure markdown="span">
  ![A car with four force arrows: driving force 3000 N forwards, air resistance and friction 1000 N backwards, weight 12 000 N down and support force 12 000 N up. Net force is 2000 N forwards](../images/physics/forces-and-newtons-laws/car-forces.svg)
  <figcaption>A free-body diagram. The up and down forces are balanced; the forwards and backwards forces are not, so the car speeds up.</figcaption>
</figure>

<div class="sim"><iframe src="https://phet.colorado.edu/sims/html/forces-and-motion-basics/latest/forces-and-motion-basics_all.html" title="Forces and Motion: Basics (PhET simulation)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🧪 <strong>Simulation: Forces and Motion: Basics</strong>. Try this: On the Net Force screen, add people to each side of the rope. When is the net force zero? <a href="https://phet.colorado.edu/sims/html/forces-and-motion-basics/latest/forces-and-motion-basics_all.html">Open full screen</a>. (PhET Interactive Simulations, University of Colorado Boulder, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</p>

## Newton's first law: things keep doing what they're doing

> An object stays still, or keeps moving at a constant speed in a straight line, unless a net force acts on it.

This tendency to keep doing the same thing is called **inertia**. The more mass an object has, the more inertia it has, and the harder it is to start, stop or turn.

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

The formula is:

\[ \text{force} = \text{mass} \times \text{acceleration} \qquad F = ma \]

- \(F\) is the **net** force, in newtons (**N**)
- \(m\) is the mass, in kilograms (**kg**)
- \(a\) is the acceleration, in metres per second squared (**m/s²**)

So 1 newton is the force that gives a 1 kg mass an acceleration of 1 m/s².

You can rearrange it with a formula triangle, just like the speed formula: \(a = \dfrac{F}{m}\) and \(m = \dfrac{F}{a}\).

**Worked example 2: finding the force**

What net force is needed to accelerate a 1200 kg car at 2 m/s²?

- **Given:** \(m = 1200\ \text{kg}\), \(a = 2\ \text{m/s}^2\)
- **Unknown:** \(F\)
- **Equation:** \(F = ma\)
- **Substitute:** \(F = 1200 \times 2\)
- **Solve:** **\(F = 2400\ \text{N}\)**

**Worked example 3: finding the acceleration**

A 50 kg skateboarder is pushed with a net force of 100 N. What is their acceleration?

- **Given:** \(F = 100\ \text{N}\), \(m = 50\ \text{kg}\)
- **Unknown:** \(a\)
- **Equation:** \(a = \dfrac{F}{m}\)
- **Substitute:** \(a = \dfrac{100}{50}\)
- **Solve:** **\(a = 2\ \text{m/s}^2\)**

**Worked example 4: net force first**

A 2 kg box is pulled right with a force of 14 N. Friction pulls left with 4 N. What is its acceleration?

- First find the net force: \(14 - 4 = 10\ \text{N}\) to the right.
- Then use \(a = \dfrac{F}{m} = \dfrac{10}{2}\)
- **\(a = 5\ \text{m/s}^2\)** to the right.

!!! misconception "Common mix-up"
    **Wrong idea:** Use the biggest force in \(F = ma\).

    **Actually:** \(F\) is always the **net** force. Work out the net force first, then use it.

### Investigating force, mass and acceleration

A common experiment uses a trolley on a flat track, pulled by a string over a pulley with hanging masses. Light gates, a data logger, a ticker timer or slow-motion video measure the acceleration.

- To test **force**: keep the trolley's mass the same and change the hanging mass (the pulling force). More force gives more acceleration.
- To test **mass**: keep the pulling force the same and add masses to the trolley. More mass gives less acceleration.

Only change one variable at a time, and repeat each trial (see [Planning](../skills/planning.md)).

### Weight is a force too

**Weight** is the force of gravity on a mass. It is \(F = ma\) where the acceleration is due to gravity, \(g\). On Earth, \(g\) is about \(9.8\ \text{m/s}^2\):

\[ W = mg \]

A 60 kg student has a weight of \(60 \times 9.8 = 588\ \text{N}\) on Earth. On the Moon, where \(g\) is about \(1.6\ \text{m/s}^2\), their weight is only about 96 N, but their mass is still 60 kg.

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

!!! misconception "Common mix-up"
    **Wrong idea:** The action and reaction forces cancel out, so nothing can ever move.

    **Actually:** The two forces act on **different objects**, so they don't cancel. When you push off a wall on a skateboard, the wall's force acts on **you** and makes you move. Your force acts on the **wall**, which is fixed to the building.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/72/2016_Falcon_9_at_Vandenberg_Air_Force_Base.jpg/960px-2016_Falcon_9_at_Vandenberg_Air_Force_Base.jpg" alt="A tall white rocket standing upright on its launch pad by the sea" width="960" height="640" loading="lazy">
  <figcaption>A rocket pushes hot gas down; the gas pushes the rocket up. That's Newton's third law.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:2016_Falcon_9_at_Vandenberg_Air_Force_Base.jpg">SpaceX</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>, via Wikimedia Commons</span></figcaption>
</figure>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/eU3ULRgS8Vk?rel=0" title="Newton's Third Law (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Newton's Third Law</strong> (FuseSchool; 4:48)</p>

## Newton's laws in real life: car safety

Car safety features are designed around Newton's laws.

- **Seatbelts** (first law): in a crash the car stops, but your body keeps moving. The seatbelt supplies the force that stops you, instead of the dashboard or windscreen.
- **Crumple zones and airbags** (second law): they make the stop take longer. If the change in velocity happens over a longer time, the deceleration is smaller, so by \(F = ma\) the force on the people inside is smaller.
- **Headrests** (first law): in a rear-end crash, the car is pushed forward suddenly. Your head would stay behind and snap backwards without the headrest pushing it forward with the rest of you.

??? extension "Extension: momentum"

    **Momentum** is mass × velocity (\(p = mv\)), measured in kg m/s. A heavy truck and a fast bullet both have a lot of momentum. Newton actually wrote his second law in terms of momentum: the net force equals how quickly the momentum changes. This is why airbags work: stopping your momentum over a longer time needs a smaller force.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/f/f7/Crash-test-with-airbag-and-safty-belt.jpg/960px-Crash-test-with-airbag-and-safty-belt.jpg" alt="Crash test dummies inside a car after a crash test, with airbags inflated" width="960" height="652" loading="lazy">
  <figcaption>A 40 km/h crash test by Transport for NSW. Seatbelts and airbags slow the dummies down more gently.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Crash-test-with-airbag-and-safty-belt.jpg">Transport for NSW</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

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
| Action–reaction pair | The two equal and opposite forces in Newton's third law. They act on different objects. |

## Explore more

- 🖥️ PhET: [Forces and Motion: Basics](https://phet.colorado.edu/en/simulations/forces-and-motion-basics) (tug of war, net force, friction and acceleration)
- 🖥️ Interactive: [Gravity Wars](https://gravity-wars.xtattik.workers.dev/gravity-wars.html){target="_blank" rel="noopener"} (extension). Launch shots between planets and watch gravity curve them.
- 🖥️ Interactive: [Bridge Builder](https://bridge-builder-web.xtattik.workers.dev/Bridge%20Builder.html){target="_blank" rel="noopener"}. Build a bridge, run a train over it and see which parts are pulled (tension) or squashed (compression).
