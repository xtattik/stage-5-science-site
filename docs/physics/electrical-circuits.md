# Electrical circuits

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Energy** (SC5-EGY-01)

    - [Identify the parts of a complete circuit](#what-makes-a-complete-circuit)
    - [Build circuits with several components and draw circuit diagrams](#drawing-circuit-diagrams) *(practical)*
    - [Measure and compare voltage and current in series and parallel circuits](#series-and-parallel-circuits) *(practical)*
    - [Investigate the relationship between voltage, current and resistance (Ohm's law, V = IR)](#ohms-law) *(practical)*
    - [Compare energy transformed over time in circuits or appliances](#energy-and-power-in-circuits) *(practical)*
    - [Investigate energy star ratings of appliances and how they are decided](#energy-ratings) *(practical)*

    Points marked *practical* need a class activity too. This page has the background.

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**In a circuit, the voltage pushes the current around the loop and the resistance holds it back. Ohm's law (\(V = IR\)) links all three, and the way components are joined (in series or in parallel) changes how current and voltage are shared.** Knowing this lets us measure circuits, predict them, and work out how much energy appliances use.

!!! info "Before you start"
    - Current only flows around a **complete circuit** (a closed loop).
    - **Current** (\(I\)) is the flow of electric charge, measured in **amps (A)** with an **ammeter**.
    - **Voltage** (\(V\)) is the "push" that gives energy to the charges, measured in **volts (V)** with a **voltmeter**.
    - **Resistance** (\(R\)) is how much a component slows the current, measured in **ohms (Ω)**.
    - Revise circuits, symbols and the water-pipe analogy on the Stage 4 [Electrical circuits](https://stage-4-science-help.xtattik.workers.dev/physics/electrical-circuits/) page if you need to.

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Workbook: Electrical circuits"
    Make your own notes as you read. The [printable workbook (PDF)](../files/workbooks/electrical-circuits.pdf) has note scaffolds, practice questions at every level of the [rubric](../resources/rubrics.md), a self-check and answers.
<!-- /workbook-link -->

## What makes a complete circuit?

Every working circuit needs:

1. an **energy source** that provides the push (a cell, battery or power pack)
2. **conducting wires** that make a complete loop
3. at least one **load**: a component that changes electrical energy into another form, such as a lamp (light), motor (movement) or heater (heat)
4. usually a **switch**, to open and close the loop.

If there's a gap anywhere in the loop, no current flows anywhere in that loop.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/a/a0/Electric_guide_3%C3%972.5_mm.jpg/960px-Electric_guide_3%C3%972.5_mm.jpg" alt="The end of an electrical cable cut open to show three copper wires inside coloured plastic insulation" width="960" height="689" loading="lazy">
  <figcaption>Inside a power cable: copper wires conduct the current, and plastic insulation stops it escaping.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Electric_guide_3%C3%972.5_mm.jpg">Petar Milošević</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

!!! tip "Picture it: a delivery run"
    Imagine trucks driving around a loop road.

    - The **battery** is the warehouse. It loads each truck with parcels (energy).
    - The **trucks** are the charges. **Current** is how many trucks pass you each second.
    - **Voltage** is how many parcels each truck carries.
    - The **lamp** is a house where the parcels are delivered. The trucks leave empty, but they all keep going.
    - **Resistance** is a narrow, bumpy road that slows the trucks.

    No trucks are lost along the way. That's why the current is the same before and after a lamp.

!!! tip "Try it: Circuit Lab"
    New to circuits? Start with the **[walkthrough](https://classroom-sims.xtattik.workers.dev/circuit-lab/){target="_blank" rel="noopener"}**. Then **[fix five circuits that won’t light](https://classroom-sims.xtattik.workers.dev/circuit-lab/?mode=light){target="_blank" rel="noopener"}**, and **[follow the current through a lamp](https://classroom-sims.xtattik.workers.dev/circuit-lab/?mode=current){target="_blank" rel="noopener"}** to see what gets used up and what doesn't.

## Drawing circuit diagrams

Scientists draw circuits with standard **symbols**, so anyone in the world can read them.

| Symbol | Component | What it does |
| --- | --- | --- |
| ![Cell symbol](../images/physics/electrical-circuits/cell-symbol.svg){ .circuit-symbol } | **Cell** | Provides the push. The long line is positive (+). |
| ![Battery symbol, two cells joined](../images/physics/electrical-circuits/battery-symbol-two-cells.svg){ .circuit-symbol } | **Battery** | Two or more cells joined, giving a bigger voltage. |
| ![Closed switch symbol](../images/physics/electrical-circuits/closed-switch-symbol.svg){ .circuit-symbol } | **Switch (closed)** | Completes the loop, so current flows. |
| ![Open switch symbol](../images/physics/electrical-circuits/open-switch-symbol.svg){ .circuit-symbol } | **Switch (open)** | Makes a gap, so no current flows. |
| ![Lamp symbol](../images/physics/electrical-circuits/lamp-symbol.svg){ .circuit-symbol } | **Lamp** | Changes electrical energy into light (and heat). |
| ![Resistor symbol](../images/physics/electrical-circuits/resistor-symbol.svg){ .circuit-symbol } | **Resistor** | Reduces the current. |
| ![Variable resistor symbol](../images/physics/electrical-circuits/variable-resistor-symbol.svg){ .circuit-symbol } | **Variable resistor** | A resistor you can adjust, like a dimmer. |
| ![Diode symbol](../images/physics/electrical-circuits/diode-symbol.svg){ .circuit-symbol } | **Diode** | Lets current flow one way only. |
| ![LED symbol](../images/physics/electrical-circuits/led-light-emitting-diode-symbol.svg){ .circuit-symbol } | **LED** | A diode that gives out light. |
| ![Ammeter symbol](../images/physics/electrical-circuits/ammeter-symbol.svg){ .circuit-symbol } | **Ammeter** | Measures current. Connect it **in series** (in the loop). |
| ![Voltmeter symbol](../images/physics/electrical-circuits/voltmeter-symbol.svg){ .circuit-symbol } | **Voltmeter** | Measures voltage. Connect it **in parallel** (across a component). |

**Rules for neat circuit diagrams**

- Draw wires as **straight lines** with square corners, using a ruler.
- Don't leave gaps where wires join components.
- Put a dot where wires join at a junction.
- Draw the ammeter in the loop, and the voltmeter on its own little loop across the component you're measuring.

<figure markdown="span">
  ![Circuit diagram with an ammeter in series in the main loop and a voltmeter in parallel across a lamp](../images/physics/electrical-circuits/circuit-with-an-ammeter-in-series-and-a-voltmeter-in-parallel-across-a-lamp.svg)
  <figcaption>An ammeter goes in the loop (series). A voltmeter goes across the lamp (parallel).</figcaption>
</figure>

!!! misconception "Common mix-up"
    **Wrong idea:** Current gets used up as it goes through a lamp, so there's less current after it.

    **Actually:** The current is the **same** going in and coming out of a lamp. What the lamp uses is **energy**, which the charges carry. An ammeter placed before the lamp and one placed after it give the same reading.

## Series and parallel circuits

### Series circuits

In a **series circuit**, all the components are joined **one after another in a single loop**. There is only one path for the current.

- The **current is the same** everywhere in the loop.
- The **voltage is shared** between the components. The voltages across each one **add up** to the supply voltage.
- If one lamp breaks, the loop is broken and **everything goes off**.
- Adding more lamps makes each lamp **dimmer**, because they share the voltage.

### Parallel circuits

In a **parallel circuit**, the components are on **separate branches**. The current has more than one path.

- Each branch gets the **full supply voltage**.
- The **current splits** between the branches. The branch currents **add up** to the total current from the supply.
- If one lamp breaks, the others **stay on**, because their branches are still complete.
- Adding more lamps doesn't make them dimmer, but the supply has to provide more total current, so a battery runs flat faster.

<figure markdown="span">
  ![Left: a series circuit with a 6 V battery and two identical lamps. Ammeters read 0.25 A everywhere; voltmeters read 3 V across each lamp. Right: a parallel circuit with a 6 V battery and two identical lamps on branches. Each branch ammeter reads 0.5 A, the main ammeter reads 1 A; each lamp has 6 V across it](../images/physics/electrical-circuits/series-parallel-readings.svg)
  <figcaption>Typical meter readings with a 6 V battery and two identical lamps.</figcaption>
</figure>

| | Series | Parallel |
| --- | --- | --- |
| Number of paths | One | More than one |
| Current | Same everywhere | Splits between branches, then adds back up |
| Voltage | Shared between components (adds up to supply) | Same as supply across each branch |
| If one lamp breaks | All go off | Others stay on |
| Example | Old Christmas lights, a torch | The power points and lights in your house |

???+ example "Worked examples: meter readings in series"

    === "1. Follow: a lamp and a buzzer"

        **Question:** A 9 V battery is connected to a lamp and a buzzer **in series**. The voltmeter across the lamp reads 5 V, and an ammeter next to the battery reads 0.2 A. Find the voltage across the buzzer and the current through it.

        1. **Series rule for voltage:** it's shared, so the voltages add up to the supply. 5 + buzzer = 9.
        2. **Solve:** buzzer = 9 − 5 = **4 V**.
        3. **Series rule for current:** it's the same everywhere, so the current through the buzzer is **0.2 A**.

    === "2. Less help: three identical lamps"

        **Question:** Three identical lamps are in series with a 12 V battery. What is the voltage across each?

        - They share the voltage equally: 12 ÷ 3 = **4 V** each.

    === "3. Your turn: a motor and two lamps"

        **Question:** A motor and two identical lamps are in series with a 6 V battery. The voltage across the motor is 3 V. The current through the motor is 0.4 A. Find the voltage across each lamp and the current through each lamp.

        **Step 1.** How much voltage is left for the two lamps?

        ??? success "Check step 1"
            6 − 3 = **3 V**

        **Step 2.** How do two identical lamps share it?

        ??? success "Check step 2"
            3 ÷ 2 = **1.5 V each**

        **Step 3.** What is the current through each lamp?

        ??? success "Check step 3"
            **0.4 A**, because current is the same everywhere in series.

???+ example "Worked examples: meter readings in parallel"

    === "1. Follow: two lamps"

        **Question:** Two lamps are **in parallel** with a 6 V battery. One branch carries 0.3 A and the other carries 0.2 A. Find the voltage across each lamp and the current from the battery.

        1. **Parallel rule for voltage:** every branch gets the full supply, so each lamp has **6 V**.
        2. **Parallel rule for current:** the branch currents add up. 0.3 + 0.2 = **0.5 A** from the battery.

    === "2. Less help: finding a missing branch"

        **Question:** The battery supplies 0.9 A to two branches. One branch carries 0.5 A. What is in the other?

        - 0.9 − 0.5 = **0.4 A**

    === "3. Your turn: three branches"

        **Question:** A 12 V supply runs three branches in parallel: 1.0 A, 0.5 A and 0.5 A. The 1.0 A branch is then switched off. What changes?

        **Step 1.** What is the total current before the change?

        ??? success "Check step 1"
            1.0 + 0.5 + 0.5 = **2.0 A**

        **Step 2.** What is the total current after?

        ??? success "Check step 2"
            0.5 + 0.5 = **1.0 A**

        **Step 3.** What happens to the voltage and current in the other two branches?

        ??? success "Check step 3"
            **Nothing changes.** Each still has 12 V and 0.5 A, because its own loop is still complete.

!!! tip "Try it: brighter or dimmer?"
    [![Two circuits side by side, each with a power pack, a switch and a glowing lamp](../images/sims/circuit.jpg){ .sim-shot loading=lazy }](https://classroom-sims.xtattik.workers.dev/circuit-lab/){target="_blank" rel="noopener"}

    [Explore virtually (opens in a new tab)](https://classroom-sims.xtattik.workers.dev/circuit-lab/){ .md-button target="_blank" rel="noopener" }

    In Circuit Lab, **[add lamps in series and in parallel](https://classroom-sims.xtattik.workers.dev/circuit-lab/?mode=add){target="_blank" rel="noopener"}** and predict what happens to the brightness. Then **[connect an ammeter and a voltmeter](https://classroom-sims.xtattik.workers.dev/circuit-lab/?mode=measure){target="_blank" rel="noopener"}** and find the pattern in the readings. When you feel ready, **[predict and test seven tricky circuits](https://classroom-sims.xtattik.workers.dev/circuit-lab/?mode=predict){target="_blank" rel="noopener"}**.

    Another option: [PhET's Circuit Construction Kit: DC](https://phet.colorado.edu/sims/html/circuit-construction-kit-dc/latest/circuit-construction-kit-dc_all.html){target="_blank" rel="noopener"}.

### Why homes use parallel circuits

- Every power point gets the **full 230 V**, so appliances work properly however many are on.
- You can switch **one** thing off and the rest stay on.
- If one globe fails, the others keep working.

There's a catch. Every extra appliance adds to the **total current** in the main wires. Too much current makes wires hot and can start a fire. A **circuit breaker** switches the circuit off if the current gets too high.

!!! tip "Try it: design a circuit"
    **[Wire up a torch, party lights, a cubby house and a model house](https://classroom-sims.xtattik.workers.dev/circuit-lab/?mode=jobs){target="_blank" rel="noopener"}**. Then **[overload a kitchen](https://classroom-sims.xtattik.workers.dev/circuit-lab/?mode=jobs&job=5){target="_blank" rel="noopener"}** and see why the circuit breaker trips.

!!! tip "Try it (extension): what's in the box?"
    [![A box of hidden parts with its lid off. Three resistors join terminals A, B and C, and orange dots show the current](../images/sims/black-box.jpg){ .sim-shot loading=lazy }](https://classroom-sims.xtattik.workers.dev/black-box/){target="_blank" rel="noopener"}

    [Explore virtually (opens in a new tab)](https://classroom-sims.xtattik.workers.dev/black-box/){ .md-button target="_blank" rel="noopener" }

    In Black Box Circuits, a circuit is sealed in a box and you can only test it from the outside. Start with **[wires and a test lamp](https://classroom-sims.xtattik.workers.dev/black-box/?mode=lineup&level=1){target="_blank" rel="noopener"}**, then **[work out how some equal resistors are joined](https://classroom-sims.xtattik.workers.dev/black-box/?mode=lineup&level=2){target="_blank" rel="noopener"}**. The walkthrough shows you how to find the resistance of parts in series and in parallel.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/8Z0jhQeYDUE?rel=0" title="Series and Parallel Circuits (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Series and Parallel Circuits</strong> (FuseSchool; 4:56)</p>

## Ohm's law

For many components, such as a resistor or a length of wire at a steady temperature, the current is **directly proportional** to the voltage: double the voltage and the current doubles. The link is **Ohm's law**:

\[ \text{voltage} = \text{current} \times \text{resistance} \qquad V = IR \]

- \(V\) is the voltage, in volts (**V**)
- \(I\) is the current, in amps (**A**)
- \(R\) is the resistance, in ohms (**Ω**)

<figure markdown="span">
  ![The Ohm's law triangle: V on top, I and R side by side underneath, with the three rearranged formulas](../images/physics/electrical-circuits/ohms-law-triangle.svg){ width="520" }
  <figcaption>Cover the letter you want to find.</figcaption>
</figure>

*Think of it like this:* water in a hose. The voltage is how hard the tap pushes, the current is how much water flows, and the resistance is how narrow the hose is. More push gives more flow. A narrower hose gives less flow.

???+ example "Worked examples: Ohm's law"

    === "1. Follow: finding current"

        **Question:** A 12 V supply is connected to a 4 Ω resistor. What current flows?

        1. **List what you know:** \(V = 12\ \text{V}\), \(R = 4\ \Omega\). You want \(I\).
        2. **Choose the formula:** cover \(I\) in the triangle. \(V\) is over \(R\), so \(I = \dfrac{V}{R}\).
        3. **Substitute:** \(I = \dfrac{12}{4}\)
        4. **Solve and add the unit:** \(I = 3\ \text{A}\)
        5. **Check with V = IR:** 3 × 4 = 12 ✓

    === "2. Less help: finding resistance"

        **Question:** The current through a lamp is 0.5 A when the voltage across it is 6 V. What is its resistance?

        - \(R = \dfrac{V}{I} = \dfrac{6}{0.5} = 12\ \Omega\)

    === "3. Your turn: finding voltage from milliamps"

        **Question:** A current of 20 mA flows through a 450 Ω resistor. What is the voltage across it?

        **Step 1.** The formula needs amps. Change 20 mA to A.

        ??? success "Check step 1"
            Divide by 1000: **0.020 A**

        **Step 2.** Which form of the formula do you need?

        ??? success "Check step 2"
            **V = I × R**

        **Step 3.** Substitute and solve.

        ??? success "Check step 3"
            0.020 × 450 = **9 V**

<div class="sim"><iframe src="https://phet.colorado.edu/sims/html/ohms-law/latest/ohms-law_all.html" title="Ohm's Law (PhET simulation)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🧪 <strong>Simulation: Ohm's Law</strong>. Try this: Change the voltage and the resistance and watch what happens to the current. <a href="https://phet.colorado.edu/sims/html/ohms-law/latest/ohms-law_all.html">Open full screen</a>. (PhET Interactive Simulations, University of Colorado Boulder, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</p>

### Investigating Ohm's law

**Aim:** to find the relationship between the voltage across a resistor and the current through it.

1. Set up a circuit with a power pack, a resistor, an ammeter **in series** and a voltmeter **in parallel** across the resistor (see [Using equipment](../skills/using-equipment.md#using-power-packs-and-accessories)).
2. Set the power pack to a low voltage, switch on, and record the voltmeter and ammeter readings.
3. Switch off between readings so the resistor doesn't heat up. Heat changes its resistance.
4. Repeat for at least five different voltages.
5. Plot a graph of **current (y-axis)** against **voltage (x-axis)**.

<figure markdown="span">
  ![A graph of current against voltage for a resistor: the points lie on a straight line through the origin](../images/physics/electrical-circuits/ohms-law-graph.svg)
  <figcaption>For a resistor, current against voltage is a straight line through the origin.</figcaption>
</figure>

**What the results show:** the points make a **straight line through the origin**. This means the current is directly proportional to the voltage, which is Ohm's law. A **steeper** line means a **smaller** resistance (more current for the same voltage).

### Using the gradient to find resistance

The **gradient** (steepness) of this graph is current ÷ voltage. Resistance is voltage ÷ current, which is that fraction upside down. So:

**resistance = 1 ÷ gradient** (when current is on the y-axis)

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/physics/resistance-from-graph.jpg" aria-label="Animation: the gradient of a current-voltage graph is 0.05, and 1 divided by the gradient gives a resistance of 20 ohms.">
  <source src="../../videos/physics/resistance-from-graph.mp4" type="video/mp4">
  <a href="../../videos/physics/resistance-from-graph.mp4">Download the clip</a>
</video>

*Watch (44 s, no sound): what the gradient means, and why resistance is 1 divided by it. It's the same problem as the first worked example below.*

???+ example "Worked examples: resistance from a graph"

    === "1. Follow: the graph above"

        **Question:** Use the current–voltage graph above to find the resistance.

        1. **Choose two points far apart on the line:** (0 V, 0 A) and (12 V, 0.6 A).
        2. **Rise:** 0.6 − 0 = 0.6 A. **Run:** 12 − 0 = 12 V.
        3. **Gradient:** 0.6 ÷ 12 = 0.05.
        4. **Resistance:** 1 ÷ 0.05 = **20 Ω**.
        5. **Check with one point:** \(R = V \div I\) = 12 ÷ 0.6 = 20 Ω ✓

    === "2. Less help: a steeper line"

        **Question:** Another line goes through (0, 0) and (6 V, 1.2 A). What is its resistance?

        - Gradient = 1.2 ÷ 6 = 0.2
        - Resistance = 1 ÷ 0.2 = **5 Ω**. Steeper line, smaller resistance. ✓

    === "3. Your turn: your own reading"

        **Question:** A straight line goes through (0, 0) and (10 V, 0.25 A). Find the resistance, then predict the current at 16 V.

        **Step 1.** Find the gradient.

        ??? success "Check step 1"
            0.25 ÷ 10 = **0.025**

        **Step 2.** Find the resistance.

        ??? success "Check step 2"
            1 ÷ 0.025 = **40 Ω**

        **Step 3.** Use Ohm's law to predict the current at 16 V.

        ??? success "Check step 3"
            16 ÷ 40 = **0.4 A**

!!! misconception "Common mix-up"
    **Wrong idea:** Ohm's law works for everything.

    **Actually:** It only works for "ohmic" components whose resistance stays the same, such as resistors at a steady temperature. A lamp filament gets hotter as the current goes up, so its resistance goes up too, and its graph curves.

<figure markdown="span">
  ![Two graphs of current against voltage. Two resistors give straight lines, with the 5 ohm line steeper than the 20 ohm line. A lamp gives a line that curves over and gets flatter](../images/physics/electrical-circuits/iv-graphs.svg)
  <figcaption>A straight line shows a constant resistance. A curve shows a resistance that changes.</figcaption>
</figure>

## Energy and power in circuits

Appliances transform electrical energy into other forms. **Power** is how fast they do it: the energy transformed each second. Power is measured in **watts (W)**. 1 W means 1 joule every second, and 1000 W = 1 **kilowatt (kW)**.

\[ \text{power} = \text{voltage} \times \text{current} \qquad P = VI \]

\[ \text{energy} = \text{power} \times \text{time} \qquad E = Pt \]

In \(E = Pt\), use power in watts and time in seconds to get energy in joules.

???+ example "Worked examples: power and energy"

    === "1. Follow: a heater left on"

        **Question:** A 2000 W heater is left on for 30 minutes. How much energy does it transform?

        1. **List what you know:** \(P = 2000\ \text{W}\), time = 30 minutes.
        2. **Change the time to seconds:** 30 × 60 = 1800 s.
        3. **Choose the formula:** \(E = Pt\)
        4. **Substitute:** \(E = 2000 \times 1800\)
        5. **Solve:** **3 600 000 J** (3.6 million joules)

    === "2. Less help: power from volts and amps"

        **Question:** A kettle runs at 230 V and draws 8 A. What is its power?

        - P = VI = 230 × 8 = **1840 W** (about 1.8 kW)

    === "3. Your turn: two lamps in a model circuit"

        **Question:** Lamp A uses 6 V and 0.5 A. Lamp B uses 6 V and 0.2 A. Compare the energy each one transforms in 2 minutes.

        **Step 1.** Find the power of each lamp.

        ??? success "Check step 1"
            A: 6 × 0.5 = **3 W**. B: 6 × 0.2 = **1.2 W**.

        **Step 2.** Change 2 minutes to seconds.

        ??? success "Check step 2"
            **120 s**

        **Step 3.** Find the energy for each.

        ??? success "Check step 3"
            A: 3 × 120 = **360 J**. B: 1.2 × 120 = **144 J**.

        **Step 4.** Compare them.

        ??? success "Check step 4"
            A transforms 2.5 times as much energy, so it is brighter (if both lamps are equally efficient).

### Kilowatt-hours and your power bill

Joules are tiny, so electricity companies use a bigger unit, the **kilowatt-hour (kWh)**. That's the energy used by a 1 kW appliance running for 1 hour. For a power bill, use power in **kW** and time in **hours**:

1. **Power in kW:** divide watts by 1000.
2. **Energy in kWh** = power in kW × time in hours.
3. **Cost** = energy in kWh × price per kWh.

???+ example "Worked examples: the cost of running an appliance"

    === "1. Follow: the heater again"

        **Question:** A 2000 W heater runs for 30 minutes. Electricity costs 30 cents per kWh. What does it cost?

        1. **Power in kW:** 2000 ÷ 1000 = 2 kW.
        2. **Time in hours:** 30 ÷ 60 = 0.5 h.
        3. **Energy:** 2 × 0.5 = 1 kWh.
        4. **Cost:** 1 × 30 = **30 cents**.

    === "2. Less help: a TV for a month"

        **Question:** A 120 W TV is on for 5 hours a day for 30 days. What does it cost at 30 cents per kWh?

        - 0.12 kW × 150 h = 18 kWh
        - 18 × 30 = 540 cents = **$5.40**

    === "3. Your turn: an air conditioner"

        **Question:** A 2.5 kW air conditioner runs for 6 hours a day for 10 days. What does it cost at 30 cents per kWh?

        **Step 1.** How many hours does it run in total?

        ??? success "Check step 1"
            6 × 10 = **60 h**

        **Step 2.** How many kWh is that?

        ??? success "Check step 2"
            2.5 × 60 = **150 kWh**

        **Step 3.** What does it cost?

        ??? success "Check step 3"
            150 × 30 = 4500 cents = **$45**

!!! tip "Try it: Power Bill Lab"
    Start with the **[walkthrough](https://classroom-sims.xtattik.workers.dev/power-bill/){target="_blank" rel="noopener"}**, then **[run a day in a family home](https://classroom-sims.xtattik.workers.dev/power-bill/?mode=home){target="_blank" rel="noopener"}** and find what costs the most. Next, **[predict and test](https://classroom-sims.xtattik.workers.dev/power-bill/?mode=predict){target="_blank" rel="noopener"}** which uses more energy: a kettle or a TV? When you are ready, try the **[calculations](https://classroom-sims.xtattik.workers.dev/power-bill/?mode=numbers){target="_blank" rel="noopener"}** and **[cut five power bills](https://classroom-sims.xtattik.workers.dev/power-bill/?mode=fix){target="_blank" rel="noopener"}**.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/Kos-Kos_city-Electricity_meter-01ASD.jpg/960px-Kos-Kos_city-Electricity_meter-01ASD.jpg" alt="Three electricity meters on the outside wall of a house" width="960" height="638" loading="lazy">
  <figcaption>Electricity meters count how many kilowatt-hours a home uses. The power bill is worked out from these readings.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Kos-Kos_city-Electricity_meter-01ASD.jpg">Asurnipal</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

## Energy ratings

In Australia, appliances like fridges, TVs, washing machines and air conditioners carry an **Energy Rating Label**.

- The **stars** compare how efficient the appliance is with others of the same type and size. **More stars means more efficient**, so it costs less to run.
- The **number** on the label is the estimated energy use per year, in **kWh**. A smaller number means it uses less energy.

The ratings come from standard tests. Each type of appliance is tested in the same way (for example, a fridge at a fixed room temperature with its doors closed), so different brands can be compared fairly. That's a controlled experiment!

### Choosing between two appliances

| | Fridge A | Fridge B |
| --- | --- | --- |
| Price | $900 | $1150 |
| Stars | 2 | 4 |
| Energy per year | 400 kWh | 250 kWh |
| Cost per year at 30c per kWh | 400 × 0.30 = $120 | 250 × 0.30 = $75 |
| **Total cost over 10 years** | 900 + 1200 = **$2100** | 1150 + 750 = **$1900** |

Fridge B saves 120 − 75 = **$45 per year**. It costs $250 more to buy, so it pays for the difference in about 250 ÷ 45 = **5 and a half years**. After that, it saves money.

A more efficient appliance often costs more to buy but less to run.

!!! tip "Try it: choose from the label"
    In the **[Power Bill Lab](https://classroom-sims.xtattik.workers.dev/power-bill/?mode=shop){target="_blank" rel="noopener"}**, use the labels to help three shoppers. Is the appliance with more stars always cheaper in the end?

??? extension "Extension: resistance in series and parallel"

    - In **series**, resistances add: \(R_{\text{total}} = R_1 + R_2\). Two 6 Ω resistors in series have a total of 12 Ω.
    - In **parallel**, the total resistance is **less** than either branch: \(\dfrac{1}{R_{\text{total}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2}\). Two 6 Ω resistors in parallel have a total of only 3 Ω, because the current has two paths.

## Test yourself

One question for each level of the topic [rubric](../resources/rubrics.md). Answer it before you open the answer. The [workbook](../resources/workbooks.md) has many more.

1. **Emerging.** Name four things most working circuits have.

    ??? success "Answer 1"
        An **energy source** (such as a battery), **conducting wires**, a **load** (such as a lamp) and a **switch**. They must make a complete loop.

2. **Developing.** Describe where an ammeter and a voltmeter go in a circuit.

    ??? success "Answer 2"
        An **ammeter** goes in the loop, **in series**. A **voltmeter** goes across a component, **in parallel**.

3. **Competent.** Two identical lamps are connected to a 6 V battery, first in series and then in parallel. Compare the voltage across each lamp, and say which arrangement is brighter.

    ??? success "Answer 3"
        **Series:** they share the voltage, so 3 V each. **Parallel:** each gets the full 6 V. The lamps are brighter in **parallel**.

4. **Proficient.** A 24 V supply drives 1.5 A through a heater. Find its resistance and its power.

    ??? success "Answer 4"
        Resistance: R = 24 ÷ 1.5 = **16 Ω**. Power: P = 24 × 1.5 = **36 W**.

5. **Mastery.** A student plugs a 2400 W heater, a 2200 W kettle and a 1000 W toaster into one 230 V power board with a 10 A limit. Use calculations to evaluate if this is safe.

    ??? success "Answer 5"
        Total power = 5600 W. I = P ÷ V = 5600 ÷ 230 = about **24 A**, more than twice the 10 A limit. This is **not safe**: the wires could overheat and start a fire, although a good power board should cut out first. Even the heater alone uses 2400 ÷ 230 = 10.4 A, so it should have its own wall socket.

## Key words

| Term | Meaning |
| --- | --- |
| Complete circuit | A closed loop of conductors that current can flow around. |
| Load | A component that changes electrical energy into another form, such as a lamp or motor. |
| Current (\(I\)) | The flow of electric charge, measured in amps (A). |
| Voltage (\(V\)) | The push that gives energy to charges, measured in volts (V). |
| Resistance (\(R\)) | How much a component opposes current, measured in ohms (Ω). |
| Ammeter | A meter that measures current. It is connected in series. |
| Voltmeter | A meter that measures voltage. It is connected in parallel. |
| Series circuit | A circuit with only one path, where components are joined one after another. |
| Parallel circuit | A circuit with more than one path, where components are on separate branches. |
| Ohm's law | Voltage equals current times resistance (\(V = IR\)). |
| Directly proportional | When one quantity doubles, the other doubles too. The graph is a straight line through the origin. |
| Power | How fast energy is transformed, measured in watts (W). |
| Kilowatt-hour (kWh) | The energy used by a 1 kW appliance in 1 hour. Used on power bills. |
| Energy Rating Label | A label on Australian appliances showing efficiency as stars and energy use per year in kWh. |

## Explore more

- 🖥️ PhET: [Circuit Construction Kit: DC](https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc) (build series and parallel circuits and measure them)
- 🖥️ PhET: [Ohm's Law](https://phet.colorado.edu/en/simulations/ohms-law) (see how V, I and R change together)
- 🖥️ Interactive: [Energy Rating calculator](https://calculator.energyrating.gov.au/) (compare the running costs of real appliances)
