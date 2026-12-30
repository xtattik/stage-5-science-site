# Energy and efficiency

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Energy** (SC5-EGY-01)

    - [Use the law of conservation of energy, with calculations, for transfers and transformations in a closed system](#the-law-of-conservation-of-energy)
    - [Explain efficiency in energy transfers](#efficiency)
    - [Explain how to improve energy efficiency](#improving-energy-efficiency)

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**Energy can't be created or destroyed. It can only be transferred or changed into other forms. But in every real machine, some of it ends up as energy we didn't want, so no machine is 100% efficient.** Efficiency tells us how much of the energy we put in does the job we wanted.

!!! info "Before you start"
    - Energy is measured in **joules (J)**. 1000 J = 1 **kilojoule (kJ)**.
    - Energy comes in different forms, such as **kinetic** (movement), **gravitational potential** (height), **chemical**, **electrical**, **thermal** (heat), **light** and **sound**. Revise these on the Stage 4 [Energy](https://stage-4-science-help.xtattik.workers.dev/physics/energy/) page if you need to.
    - You can calculate a **percentage**: divide the part by the whole and multiply by 100.

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Workbook: Energy conservation and efficiency"
    Make your own notes as you read. The [printable workbook (PDF)](../files/workbooks/energy-efficiency.pdf) has note scaffolds, practice questions at every level of the [rubric](../resources/rubrics.md), a self-check and answers.
<!-- /workbook-link -->

## Transfers and transformations

Energy can move or change in two ways:

- An **energy transfer** is when energy moves from one place or object to another **without changing form**. For example, thermal energy moves from a hot cup of tea into your hands.
- An **energy transformation** (or energy conversion) is when energy **changes form**. For example, a phone battery changes chemical energy into electrical energy, and the screen changes electrical energy into light.

We can show a transformation as a flow chart. For a torch:

**chemical energy** (battery) → **electrical energy** (wires) → **light energy** + **thermal energy** (globe)

!!! tip "Try it: Where Did the Energy Go?"
    [![A tennis ball hitting the floor, with its energy shown as elastic, kinetic and missing blocks](../images/sims/energy.jpg){ .sim-shot loading=lazy }](https://classroom-sims.xtattik.workers.dev/energy-hunt/){target="_blank" rel="noopener"}

    [Explore virtually (opens in a new tab)](https://classroom-sims.xtattik.workers.dev/energy-hunt/){ .md-button target="_blank" rel="noopener" }

    Drop a ball and watch its energy change form as it bounces. Then find where the missing energy went.

    Another option: [PhET's Energy Forms and Changes](https://phet.colorado.edu/sims/html/energy-forms-and-changes/latest/energy-forms-and-changes_all.html){target="_blank" rel="noopener"}.

## The law of conservation of energy

> Energy cannot be created or destroyed. It can only be transferred or transformed. The total amount of energy in a closed system stays the same.

A **closed system** is one where no energy can get in or out, like an imaginary sealed box. In a closed system, the energy can move around and change form, but if you add it all up, the total never changes.

*Think of it like this:* energy is like money moving between bank accounts. You can move it around, and it can end up in accounts you didn't mean (like fees), but no money appears from nowhere and none simply vanishes.

So for any device:

\[ \text{total energy in} = \text{useful energy out} + \text{wasted energy out} \]

<figure markdown="span">
  ![A skater on a frictionless ramp. At the top there is 2000 joules of potential energy. Halfway down there is 1000 joules of potential and 1000 joules of kinetic energy. At the bottom there is 2000 joules of kinetic energy. The total is always 2000 joules](../images/physics/energy/skate-ramp.svg)
  <figcaption>With no friction, the energy only changes form.</figcaption>
</figure>

On a **real** ramp there is friction, so some energy becomes heat and sound at every moment. The skater gets a little less high each time. The total is still 2000 J, but you have to count the heat and sound too.

???+ example "Worked examples: conservation of energy"

    === "1. Follow: a kettle"

        **Question:** A kettle uses 200 000 J of electrical energy. 170 000 J heats the water. How much energy is wasted?

        1. **Write the law:** total energy in = useful energy out + wasted energy out.
        2. **Put in what you know:** 200 000 = 170 000 + wasted.
        3. **Subtract to find the missing part:** wasted = 200 000 − 170 000 = **30 000 J**.
        4. **Say where it went:** it heated the kettle and the air, and a little became sound. It hasn't disappeared.

        **Answer:** 30 000 J is wasted.

    === "2. Less help: a roller coaster"

        **Question:** A roller coaster car has 80 000 J of potential energy at the top of a hill. At the bottom it has 68 000 J of kinetic energy. How much energy became heat and sound?

        - 80 000 = 68 000 + heat and sound
        - 80 000 − 68 000 = 12 000

        **Answer:** 12 000 J

    === "3. Your turn: a bouncing ball"

        **Question:** A ball has 5.0 J of potential energy before it is dropped. After it bounces, it rises to a height where it has 3.2 J. Explain what happened to the rest, using a calculation.

        **Step 1.** Write the law for this situation.

        ??? success "Check step 1"
            energy before = energy after the bounce + energy that became other forms

        **Step 2.** Calculate the missing energy.

        ??? success "Check step 2"
            5.0 − 3.2 = **1.8 J**

        **Step 3.** Where did it go?

        ??? success "Check step 3"
            It became **heat and sound** when the ball squashed against the ground. The total is still 5.0 J.

!!! misconception "Common mix-up"
    **Wrong idea:** Energy gets "used up".

    **Actually:** Energy is never destroyed. When we say a battery is "used up", its chemical energy has been changed into other forms, mostly thermal energy that has spread out into the surroundings. Spread-out heat is very hard to use again, so it seems "gone", but it is still there.

<div class="sim"><iframe src="https://phet.colorado.edu/sims/html/energy-skate-park-basics/latest/energy-skate-park-basics_all.html" title="Energy Skate Park: Basics (PhET simulation)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🧪 <strong>Simulation: Energy Skate Park: Basics</strong>. Try this: Turn on the bar graph. Watch kinetic and potential energy swap while the total stays the same. Then add friction. <a href="https://phet.colorado.edu/sims/html/energy-skate-park-basics/latest/energy-skate-park-basics_all.html">Open full screen</a>. (PhET Interactive Simulations, University of Colorado Boulder, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</p>

### Wasted energy

**Useful energy** is the energy in the form we wanted. **Wasted energy** is energy that ends up in forms we didn't want. Most wasted energy ends up as **thermal energy** (heat), often caused by **friction** or by electrical **resistance** in wires. Some ends up as **sound**.

!!! tip "Picture it: a drop of ink in a pool"
    Put a drop of ink in a swimming pool. The ink is still all there, but it's spread so thinly that you could never collect it and write with it again.

    Wasted heat is like that. A hot engine warms the air around it by a tiny amount. The energy still exists, but it's too spread out to be useful.

| Device | Energy in | Useful energy out | Wasted energy out |
| --- | --- | --- | --- |
| Light globe | Electrical | Light | Thermal |
| Electric motor | Electrical | Kinetic | Thermal, sound |
| Car engine | Chemical (fuel) | Kinetic | Thermal, sound |
| Speaker | Electrical | Sound | Thermal |
| Phone charger | Electrical | Electrical (chemical in battery) | Thermal |

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Incandescent_bulb_lamp_glowing_on_a_desk_at_night.jpg/960px-Incandescent_bulb_lamp_glowing_on_a_desk_at_night.jpg" alt="An old-style light bulb with a glowing filament on a desk at night" width="960" height="800" loading="lazy">
  <figcaption>An old-style (incandescent) bulb: most of its energy is wasted as heat, not light.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Incandescent_bulb_lamp_glowing_on_a_desk_at_night.jpg">Sihyeon0621</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/Um04eHOqGlM?rel=0" title="Conservation Of Energy (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Conservation Of Energy</strong> (FuseSchool; 3:33)</p>

## Sankey diagrams

A **Sankey diagram** is an arrow diagram that shows where the energy goes. The **width** of each arrow shows how much energy it carries.

- The energy coming in enters on the left.
- The **useful** energy goes straight on, to the right.
- The **wasted** energy bends away (usually downwards).
- The widths of the arrows coming out must add up to the width of the arrow going in, because energy is conserved.

<figure markdown="span">
  ![Two Sankey diagrams. An old incandescent globe: 100 J electrical in, only 10 J light out, 90 J heat bending away. An LED globe: 100 J in, 40 J light out, 60 J heat bending away](../images/physics/energy/sankey-globes.svg)
  <figcaption>Sankey diagrams for two light globes, each with 100 J of electrical energy going in.</figcaption>
</figure>

### Drawing one to scale

1. **Choose a scale** so that the numbers fit on grid paper, such as 1 square = 10 J.
2. **Divide each amount** by the scale. For 100 J in, 60 J useful and 40 J wasted: 10 squares, 6 squares and 4 squares.
3. **Draw the input arrow** 10 squares wide on the left.
4. **Split it:** send 6 squares straight on (useful) and bend 4 squares down (wasted).
5. **Label** each arrow with its form and its energy.
6. **Check:** 6 + 4 = 10. ✓

<figure markdown="span">
  ![A Sankey diagram on grid paper for an electric drill. 100 joules in is 10 squares wide, 60 joules of useful kinetic energy is 6 squares wide, and 40 joules of wasted heat and sound is 4 squares wide](../images/physics/energy/sankey-scale.svg)
  <figcaption>Only the width matters, not the length.</figcaption>
</figure>

!!! tip "Try it: Sankey Lab"
    Start with the **[walkthrough](https://classroom-sims.xtattik.workers.dev/sankey-lab/){target="_blank" rel="noopener"}**. Then drag the arrows to **[build five diagrams](https://classroom-sims.xtattik.workers.dev/sankey-lab/?mode=build){target="_blank" rel="noopener"}** to scale, from an LED globe to a solar panel. What happens on the screen if your arrows don't add up? Next, **[spot the mistake](https://classroom-sims.xtattik.workers.dev/sankey-lab/?mode=spot){target="_blank" rel="noopener"}** in six diagrams. If you have results from an experiment, you can **[draw your own diagram](https://classroom-sims.xtattik.workers.dev/sankey-lab/?mode=own){target="_blank" rel="noopener"}** and save it as a picture.

## Efficiency

**Efficiency** tells you what fraction of the energy going in comes out as **useful** energy. It is usually given as a percentage:

\[ \text{efficiency} = \dfrac{\text{useful energy out}}{\text{total energy in}} \times 100\% \]

???+ example "Worked examples: calculating efficiency"

    === "1. Follow: an old light globe"

        **Question:** An incandescent globe uses 100 J of electrical energy and gives out 10 J of light. What is its efficiency?

        1. **Useful energy out:** the globe's job is to make light, so 10 J.
        2. **Total energy in:** 100 J.
        3. **Write the formula:** \(\text{efficiency} = \dfrac{\text{useful out}}{\text{total in}} \times 100\%\)
        4. **Substitute:** \(\dfrac{10}{100} \times 100\%\)
        5. **Solve:** **10%**
        6. **Does it make sense?** It's less than 100%. ✓ The other 90% became heat, which is why old globes got too hot to touch.

    === "2. Less help: an electric motor"

        **Question:** A motor uses 2500 J of electrical energy and gives 2000 J of useful kinetic energy. Find its efficiency and the wasted energy.

        - \(\dfrac{2000}{2500} \times 100\% = 80\%\)
        - Wasted = 2500 − 2000 = 500 J (heat and sound)

    === "3. Your turn: a phone charger"

        **Question:** A charger takes in 50 000 J from the wall. 7500 J is wasted as heat. What is its efficiency?

        **Step 1.** This time you're given the **wasted** energy. Find the useful energy first.

        ??? success "Check step 1"
            50 000 − 7500 = **42 500 J**

        **Step 2.** Write the formula with the numbers in it.

        ??? success "Check step 2"
            \(\dfrac{42\,500}{50\,000} \times 100\%\)

        **Step 3.** Calculate it and check that it makes sense.

        ??? success "Check step 3"
            **85%**. It's less than 100%, so it's possible.

???+ example "Worked examples: working backwards from efficiency"

    === "1. Follow: finding useful energy"

        **Question:** An LED globe is 40% efficient. It takes in 600 J. How much light energy does it give out?

        1. **What does 40% mean?** 40 J of every 100 J becomes useful.
        2. **Turn the percentage into a decimal:** 40 ÷ 100 = 0.40.
        3. **Multiply by the energy in:** 0.40 × 600 = **240 J**.
        4. **Check:** 240 is a bit less than half of 600, and 40% is a bit less than half. ✓

    === "2. Less help: finding the energy in"

        **Question:** A pump is 75% efficient. It gives 3000 J of useful energy. How much energy does it take in?

        - useful = 0.75 × energy in, so energy in = 3000 ÷ 0.75
        - Energy in = **4000 J**. It must be **more** than the useful energy. ✓

    === "3. Your turn: a petrol car"

        **Question:** A car engine is 25% efficient. The car needs 150 000 J of kinetic energy to reach 60 km/h. How much chemical energy must come from the petrol?

        **Step 1.** Write 25% as a decimal.

        ??? success "Check step 1"
            **0.25**

        **Step 2.** Do you multiply or divide? Think about whether the answer should be bigger or smaller than 150 000 J.

        ??? success "Check step 2"
            **Divide.** The energy in must be bigger than the useful energy out.

        **Step 3.** Calculate the answer.

        ??? success "Check step 3"
            150 000 ÷ 0.25 = **600 000 J**

        **Step 4.** How much is wasted?

        ??? success "Check step 4"
            600 000 − 150 000 = **450 000 J**, mostly as heat.

!!! misconception "Common mix-up"
    **Wrong idea:** A really good machine could be more than 100% efficient.

    **Actually:** That would mean getting out more energy than you put in, which would break the law of conservation of energy. Every real machine wastes some energy, so real efficiencies are always **less than 100%**.

!!! tip "Try it: efficiency in the Sankey Lab"
    If a machine runs for twice as long, does its efficiency change? What if two machines work one after the other? **[Predict and test](https://classroom-sims.xtattik.workers.dev/sankey-lab/?mode=predict){target="_blank" rel="noopener"}** both. Then practise the **[calculations](https://classroom-sims.xtattik.workers.dev/sankey-lab/?mode=numbers){target="_blank" rel="noopener"}**, with new numbers each time and a worked example if you need one.

### Typical efficiencies

| Device | Rough efficiency |
| --- | --- |
| Incandescent (old-style) light globe | 5–10% |
| Petrol car engine | 20–30% |
| LED light globe | 30–50% |
| Large electric motor | 85–95% |
| Large transformer | 95–99% |

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/qTaaErZJJHI?rel=0" title="Energy Efficiency (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Energy Efficiency</strong> (FuseSchool; 3:21)</p>

## Improving energy efficiency

If we waste less energy, we need less energy to do the same job. That saves money and, when the energy comes from burning fossil fuels, it reduces pollution and greenhouse gases.

Ways to improve efficiency usually target the **wasted** energy:

- **Reduce friction:** lubricate moving parts with oil, and use smooth bearings.
- **Reduce electrical resistance:** use thicker or better-conducting wires.
- **Reduce unwanted heat transfer:** insulate hot water tanks, ovens and homes. Double-glazed windows and ceiling insulation keep heat in during winter and out during summer.
- **Choose more efficient devices:** LED globes instead of incandescent globes, and appliances with more stars on their energy rating label (see [Electrical circuits](electrical-circuits.md#energy-ratings)).
- **Use the wasted energy:** some power stations pipe their waste heat to nearby buildings to warm them. Regenerative braking in electric cars turns the car's kinetic energy back into electrical energy instead of heat.

!!! tip "Try it: cut the waste"
    Choose a change for **[five wasteful machines](https://classroom-sims.xtattik.workers.dev/sankey-lab/?mode=improve){target="_blank" rel="noopener"}** and compare the energy diagrams before and after.

### Is it worth paying more?

An efficient device often costs more to buy but less to run. To compare, add up the **total cost** over its life.

| | Old-style globe | LED globe |
| --- | --- | --- |
| Price | $2 | $6 |
| Power for the same light | 60 W | 9 W |
| Electricity used in 1000 hours | 60 kWh | 9 kWh |
| Cost of electricity at 30c per kWh | $18.00 | $2.70 |
| **Total for 1000 hours** | **$20.00** | **$8.70** |

The LED costs three times as much in the shop, but less than half as much overall.

??? extension "Extension: calculating kinetic and potential energy"

    Two forms of energy have their own formulas:

    - **Gravitational potential energy:** \(E_p = mgh\) (mass in kg × 9.8 × height in m)
    - **Kinetic energy:** \(E_k = \tfrac{1}{2}mv^2\) (half × mass in kg × speed in m/s, squared)

    With conservation of energy, you can use them together. A 2 kg ball dropped from 5 m has \(E_p = 2 \times 9.8 \times 5 = 98\ \text{J}\) at the top. Ignoring air resistance, all of that turns into kinetic energy by the bottom, so \(98 = \tfrac{1}{2} \times 2 \times v^2\), which gives \(v^2 = 98\) and \(v \approx 9.9\ \text{m/s}\).

## Test yourself

One question for each level of the topic [rubric](../resources/rubrics.md). Answer it before you open the answer. The [workbook](../resources/workbooks.md) has many more.

1. **Emerging.** Name the useful energy and the wasted energy when a hair dryer is running.

    ??? success "Answer 1"
        **Useful:** thermal energy and kinetic energy of the air (hot moving air). **Wasted:** sound.

2. **Developing.** A fan takes in 500 J and gives out 350 J of useful kinetic energy. How much energy is wasted, and what form is it in?

    ??? success "Answer 2"
        500 − 350 = **150 J**, as heat and sound.

3. **Competent.** Two toasters each take in 60 000 J. Toaster A gives 33 000 J to the bread and toaster B gives 39 000 J. Calculate each efficiency and compare them.

    ??? success "Answer 3"
        A: 33 000 ÷ 60 000 × 100 = **55%**. B: 39 000 ÷ 60 000 × 100 = **65%**. **B** is more efficient, so it wastes less energy as heat to the air.

4. **Proficient.** A lift motor is 80% efficient. It must give a load 24 000 J of potential energy. How much electrical energy does it need?

    ??? success "Answer 4"
        24 000 ÷ 0.80 = **30 000 J**. The other 6000 J becomes heat and sound.

5. **Mastery.** An advertisement says, "Our heater is 200% efficient because it makes twice the heat of other heaters!" Evaluate the claim using the law of conservation of energy.

    ??? success "Answer 5"
        The claim is **false as it's written**. An ordinary electric heater can't give out more energy than it takes in, because energy can't be created. It might make twice the heat of others, but only by taking in twice the electrical energy.

        A **heat pump** (reverse-cycle air conditioner) can bring more heat into a room than the electrical energy it uses, but it isn't creating energy. It **moves** extra heat in from the outside air, and that counts as energy in too.

## Key words

| Term | Meaning |
| --- | --- |
| Joule (J) | The unit of energy. |
| Energy transfer | Energy moving from one place or object to another without changing form. |
| Energy transformation | Energy changing from one form to another. |
| Law of conservation of energy | Energy cannot be created or destroyed, only transferred or transformed. |
| Closed system | A system where no energy can get in or out, so the total energy stays the same. |
| Useful energy | Energy that ends up in the form we wanted. |
| Wasted energy | Energy that ends up in forms we did not want, usually heat. |
| Sankey diagram | An arrow diagram where the width of each arrow shows how much energy it carries. |
| Efficiency | The percentage of the energy going in that comes out as useful energy. |

## Explore more

- 🖥️ PhET: [Energy Forms and Changes](https://phet.colorado.edu/en/simulations/energy-forms-and-changes) (build energy systems and watch the energy flow)
- 🖥️ PhET: [Energy Skate Park: Basics](https://phet.colorado.edu/en/simulations/energy-skate-park-basics) (kinetic and potential energy on a skate ramp)
