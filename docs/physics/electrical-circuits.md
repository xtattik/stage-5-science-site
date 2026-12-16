# Electrical circuits

**In a circuit, the voltage pushes the current around the loop and the resistance holds it back. Ohm's law (\(V = IR\)) links all three, and the way components are joined (in series or in parallel) changes how current and voltage are shared.** Knowing this lets us measure circuits, predict them, and work out how much energy appliances use.

!!! info "Before you start"
    - Current only flows around a **complete circuit** (a closed loop).
    - **Current** (\(I\)) is the flow of electric charge, measured in **amps (A)** with an **ammeter**.
    - **Voltage** (\(V\)) is the "push" that gives energy to the charges, measured in **volts (V)** with a **voltmeter**.
    - **Resistance** (\(R\)) is how much a component slows the current, measured in **ohms (Ω)**.
    - Revise circuits, symbols and the water-pipe analogy on the Stage 4 [Electrical circuits](https://stage-4-science-help.xtattik.workers.dev/physics/electrical-circuits/) page if you need to.

<!-- Syllabus points covered (codes from specs/stage-5-syllabus-map.md):
  EGY-07 elements of a complete circuit
  EGY-08 construct circuits and draw circuit diagrams with several components
  EGY-09 measure and compare V and I in series and parallel circuits
  EGY-10 * Ohm's law investigation (V = IR)
  EGY-11 energy transformed over time in circuits or appliances
  EGY-12 energy star ratings -->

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
  ![Left: a series circuit with a 6 V battery and two identical lamps. Ammeters read 0.5 A everywhere; voltmeters read 3 V across each lamp. Right: a parallel circuit with a 6 V battery and two identical lamps on branches. Each branch ammeter reads 0.5 A, the main ammeter reads 1 A; each lamp has 6 V across it](../images/physics/electrical-circuits/series-parallel-readings.svg)
  <figcaption>Typical meter readings with a 6 V battery and two identical lamps.</figcaption>
</figure>

| | Series | Parallel |
| --- | --- | --- |
| Number of paths | One | More than one |
| Current | Same everywhere | Splits between branches, then adds back up |
| Voltage | Shared between components (adds up to supply) | Same as supply across each branch |
| If one lamp breaks | All go off | Others stay on |
| Example | Old Christmas lights, a torch | The power points and lights in your house |

**Worked example 1: series voltages**

A 9 V battery is connected to a lamp and a buzzer in series. A voltmeter across the lamp reads 5 V. What is the voltage across the buzzer?

- In series, the voltages add up to the supply: \(5 + V_{\text{buzzer}} = 9\)
- **\(V_{\text{buzzer}} = 4\ \text{V}\)**

**Worked example 2: parallel currents**

Two lamps are connected in parallel. One branch has a current of 0.3 A and the other has 0.2 A. What current flows from the battery?

- In parallel, the branch currents add up to the total: \(0.3 + 0.2\)
- **\(I_{\text{total}} = 0.5\ \text{A}\)**

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/8Z0jhQeYDUE?rel=0" title="Series and Parallel Circuits (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Series and Parallel Circuits</strong> (FuseSchool; 4:56)</p>

<div class="sim"><iframe src="https://phet.colorado.edu/sims/html/circuit-construction-kit-dc/latest/circuit-construction-kit-dc_all.html" title="Circuit Construction Kit: DC (PhET simulation)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🧪 <strong>Simulation: Circuit Construction Kit: DC</strong>. Try this: Build a series and a parallel circuit with two bulbs. Which bulbs are brighter? What happens when you remove one? <a href="https://phet.colorado.edu/sims/html/circuit-construction-kit-dc/latest/circuit-construction-kit-dc_all.html">Open full screen</a>. (PhET Interactive Simulations, University of Colorado Boulder, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</p>

??? extension "Extension: switches that make decisions"
    Put **two switches in series** with a lamp, and the lamp only lights if switch A **and** switch B are closed. Put them **in parallel**, and it lights if A **or** B is closed. Computers are built from billions of tiny circuits like these, called **logic gates** (AND, OR and NOT).

    Try **[Circuit Scramble](https://circuit-scramble.xtattik.workers.dev/){target="_blank" rel="noopener"}**: flip the switches and inputs to get power through the logic gates to the end. There are 135 puzzles, and they get much harder.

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

**Worked example 3: finding current**

A 12 V supply is connected to a 4 Ω resistor. What current flows?

- **Given:** \(V = 12\ \text{V}\), \(R = 4\ \Omega\)
- **Unknown:** \(I\)
- **Equation:** \(I = \dfrac{V}{R}\)
- **Substitute:** \(I = \dfrac{12}{4}\)
- **Solve:** **\(I = 3\ \text{A}\)**

**Worked example 4: finding resistance**

The current through a lamp is 0.5 A when the voltage across it is 6 V. What is its resistance?

- **Given:** \(V = 6\ \text{V}\), \(I = 0.5\ \text{A}\)
- **Unknown:** \(R\)
- **Equation:** \(R = \dfrac{V}{I}\)
- **Substitute:** \(R = \dfrac{6}{0.5}\)
- **Solve:** **\(R = 12\ \Omega\)**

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

!!! misconception "Common mix-up"
    **Wrong idea:** Ohm's law works for everything.

    **Actually:** It only works for "ohmic" components whose resistance stays the same, such as resistors at a steady temperature. A lamp filament gets hotter as the current goes up, so its resistance goes up too, and its graph curves.

## Energy and power in circuits

Appliances transform electrical energy into other forms. **Power** is how fast they do it: the energy transformed each second. Power is measured in **watts (W)**. 1 W means 1 joule every second, and 1000 W = 1 **kilowatt (kW)**.

\[ \text{power} = \text{voltage} \times \text{current} \qquad P = VI \]

\[ \text{energy} = \text{power} \times \text{time} \qquad E = Pt \]

In \(E = Pt\), use power in watts and time in seconds to get energy in joules.

**Worked example 5: energy used by a heater**

A 2000 W heater is left on for 30 minutes. How much energy does it transform?

- **Given:** \(P = 2000\ \text{W}\), \(t = 30\ \text{min} = 30 \times 60 = 1800\ \text{s}\)
- **Unknown:** \(E\)
- **Equation:** \(E = Pt\)
- **Substitute:** \(E = 2000 \times 1800\)
- **Solve:** **\(E = 3\,600\,000\ \text{J}\)** (3.6 million joules)

### Kilowatt-hours and your power bill

Joules are tiny, so electricity companies use a bigger unit, the **kilowatt-hour (kWh)**. That's the energy used by a 1 kW appliance running for 1 hour. For a power bill, use power in **kW** and time in **hours**:

**Worked example 6: what does it cost?**

The same 2 kW heater runs for 0.5 hours. Electricity costs 30 cents per kWh.

- Energy \(= 2\ \text{kW} \times 0.5\ \text{h} = 1\ \text{kWh}\)
- Cost \(= 1 \times 30\) = **30 cents**

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/Kos-Kos_city-Electricity_meter-01ASD.jpg/960px-Kos-Kos_city-Electricity_meter-01ASD.jpg" alt="Three electricity meters on the outside wall of a house" width="960" height="638" loading="lazy">
  <figcaption>Electricity meters count how many kilowatt-hours a home uses. The power bill is worked out from these readings.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Kos-Kos_city-Electricity_meter-01ASD.jpg">Asurnipal</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

## Energy ratings

In Australia, appliances like fridges, TVs, washing machines and air conditioners carry an **Energy Rating Label**.

- The **stars** compare how efficient the appliance is with others of the same type and size. **More stars means more efficient**, so it costs less to run.
- The **number** on the label is the estimated energy use per year, in **kWh**. A smaller number means it uses less energy.

The ratings come from standard tests. Each type of appliance is tested in the same way (for example, a fridge at a fixed room temperature with its doors closed), so different brands can be compared fairly. That's a controlled experiment!

**Worked example 7: comparing two fridges**

Fridge A uses 400 kWh per year. Fridge B uses 250 kWh per year. Electricity costs 30 cents per kWh. How much would you save each year with fridge B?

- Difference \(= 400 - 250 = 150\ \text{kWh}\) per year
- Saving \(= 150 \times 30 = 4500\) cents = **$45 per year**

Over a fridge's 10-year life, that's $450. A more efficient appliance often costs more to buy but less to run.

??? extension "Extension: resistance in series and parallel"

    - In **series**, resistances add: \(R_{\text{total}} = R_1 + R_2\). Two 6 Ω resistors in series have a total of 12 Ω.
    - In **parallel**, the total resistance is **less** than either branch: \(\dfrac{1}{R_{\text{total}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2}\). Two 6 Ω resistors in parallel have a total of only 3 Ω, because the current has two paths.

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
- 🖥️ Interactive: [Circuit Scramble](https://circuit-scramble.xtattik.workers.dev/){target="_blank" rel="noopener"} (extension). Logic gate puzzles: get power to the end.
