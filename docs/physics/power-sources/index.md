# Power sources in detail

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Energy** (SC5-EGY-01)

    - Describe how electricity is produced from different sources
    - Evaluate renewable and non-renewable sources for electricity (efficiency, cost, technology)
    - In context: use data and research to evaluate alternative energy sources for meeting global demand

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**Every way of making electricity has a cost to build, a cost to run, and an effect on people and the environment. To judge which power source is "best", you have to compare all of these, not just one.** This section looks at each power source used (or tested) in Australia, one page each.

!!! info "Before you start"
    - Most power stations spin a **turbine** connected to a **generator** (see [Energy sources and the future](../energy-sources.md)).
    - **Renewable** sources won't run out. **Non-renewable** sources will.
    - **Efficiency** is how much of the energy put in comes out as useful energy (see [Energy and efficiency](../energy.md)).

## How each page is set out

Every power source page has the same five parts, so you can compare them easily:

1. **Cost**: how much it costs to build, and how much each unit of electricity costs.
2. **How it makes electricity**: the steps and the energy transformations.
3. **Advantages**: what it is good at.
4. **Limitations**: its problems, for the environment, for health, for cost and for resources.
5. **Evaluation**: weighing up the advantages and limitations to make a judgement.

## Understanding the cost numbers

Power stations are huge, so their costs use some big units. You only need three ideas.

**1. Size: megawatts (MW).** A **megawatt** is a million watts. It tells you how much power a station can produce at once. A large coal power station is about 2000 MW. One big wind turbine is about 5 MW.

**2. Cost to build: dollars per megawatt.** To compare stations of different sizes, we divide the building cost by the size. For example, a solar farm costs about **\$1.6 million per MW** to build, but a nuclear power station would cost about **\$9.7 million per MW**.

**3. Cost of the electricity: dollars per megawatt-hour ($/MWh).** A **megawatt-hour** is the energy made by running 1 MW for one hour. That is roughly what 50 homes use in a day. The **levelised cost of electricity** (LCOE) adds up everything a power station costs over its whole life (building, fuel, workers, repairs) and divides it by all the electricity it will ever make.

*Think of it like this:* buying a car. One car is cheap to buy but uses lots of petrol. Another costs more to buy but uses no petrol. To compare them fairly, you add the price and the fuel over all the years you own it. The levelised cost does the same for power stations.

!!! misconception "Common mix-up"
    **Wrong idea:** The power source with the lowest cost per MWh will always give us the cheapest electricity.

    **Actually:** Solar and wind are the cheapest to make, but they don't work all the time. We also have to pay for **storage** (batteries, pumped hydro), backup and new **transmission lines** to move the power around. Even with these extra costs, CSIRO found a grid based mostly on renewables is still the cheapest option for Australia, but the extra costs matter.

## Comparing the costs

The table and chart below use Australian dollars and the latest figures from **CSIRO's GenCost report** (draft released December 2026), which compares the cost of building new power stations in Australia. Some sources (hydro, geothermal, biomass) are not in GenCost, so their figures come from other reports and are only a rough guide.

| Source | Renewable? | Cost to build (per MW) | Cost of electricity ($/MWh) | Works any time? | CO₂ while running |
| --- | --- | --- | --- | --- | --- |
| [Solar](solar.md) | Yes | \$1.6 million | \$53–\$89 | No, daytime only | None |
| [Wind (onshore)](wind.md) | Yes | \$3.4 million | \$80–\$133 | No, only when windy | None |
| [Black coal](coal.md) | No | \$6.8 million | \$119–\$200 | Yes | Very high |
| [Natural gas](natural-gas.md) | No | \$2.5 million | \$133–\$195 | Yes | High |
| [Large nuclear](nuclear.md) | No | \$9.7 million | \$191–\$312 | Yes | None |
| [Small nuclear (SMR)](nuclear.md) | No | \$26.5 million | \$412–\$684 | Yes | None |
| [Wind (offshore)](wind.md) | Yes | \$5.6 million | \$160–\$209 | No, only when windy | None |
| [Hydro](hydro.md) | Yes | About \$10 million (Snowy 2.0) | Varies a lot | Yes, if water is stored | None |
| [Biomass](biomass.md) | Yes, if regrown | \$9.5 million (small) | About \$130 (world average) | Yes | Released, but regrowing plants take it back in |
| [Geothermal](geothermal.md) | Yes | No Australian figure | About \$90 (world average) | Yes | Very low |
| [Wave](wave.md) | Yes | \$16.5 million | Very high (still being tested) | Mostly | None |
| [Tidal](tidal.md) | Yes | \$12.9 million | About \$400–\$550 (early projects overseas) | Yes, predictable | None |

<figure markdown="span">
  ![Range bar chart of the cost of electricity from new power stations in Australia in 2026. Solar 53 to 89 dollars per megawatt-hour, onshore wind 80 to 133, black coal 119 to 200, gas 133 to 195, offshore wind 160 to 209, large nuclear 191 to 312, small nuclear 412 to 684](../../images/physics/power-sources/cost-ranges-2026.svg)
  <figcaption>The cost of electricity from a new power station built in Australia (2026 dollars). Shorter bars to the left are cheaper. Data: CSIRO GenCost 2026-27 draft.</figcaption>
</figure>

**Reading the data:** solar is the cheapest new power source, and wind is next. New coal and gas cost about twice as much as solar. Nuclear costs the most, partly because Australia has never built a nuclear power station, so the first one would be extra expensive.

??? extension "Extension: why the numbers are ranges"

    Each cost is a range (for example \$53–\$89) because real projects differ. A solar farm in sunny Queensland makes more electricity than the same farm in cloudy Tasmania, so its cost per MWh is lower. Costs also depend on interest rates, how far the station is from the grid, and the price of fuel. For coal and gas, the range also depends on whether the station runs all the time or only some of the time. When a source is described as "the cheapest", it means its whole range sits below the others.

!!! tip "Try it: plan a whole grid"
    Use these costs in the **[Power Grid Lab](https://classroom-sims.xtattik.workers.dev/grid-lab/?mode=plan){target="_blank" rel="noopener"}**. Choose how much of each source to build, test it on an ordinary day, a still, cloudy week and a heatwave, and compare the cost and the carbon dioxide.

## Efficiency of power stations

No power station turns all its energy into electricity. The rest is wasted, mostly as heat. A **Sankey diagram** (see [Energy and efficiency](../energy.md#sankey-diagrams)) shows this clearly: the arrow for wasted heat from a coal power station is wider than the arrow for electricity.

\[ \text{efficiency} = \dfrac{\text{useful energy out}}{\text{total energy in}} \times 100\% \]

| Power source | Rough efficiency | Where the rest goes |
| --- | --- | --- |
| Hydro | About 90% | Friction and heat in the turbine and generator |
| Gas (combined cycle) | About 55–60% | Heat in the exhaust and cooling water |
| Coal | About 33–40% | Heat in the cooling towers and exhaust |
| Nuclear | About 33% | Heat in the cooling water |
| Wind turbine | About 35–45% of the wind's energy | Wind that passes through, friction |
| Solar panel | About 20–23% of the sunlight | Reflected light and heat |

!!! misconception "Common mix-up"
    **Wrong idea:** Solar panels are a bad choice because they are only about 20% efficient.

    **Actually:** Efficiency matters most when you pay for the fuel. Sunlight is free and never runs out, so wasting some of it costs nothing. A coal station that is 35% efficient wastes coal that had to be mined, transported and paid for.

## How fossil fuels formed

**Coal**, **oil** and **natural gas** are called **fossil fuels** because they formed from the remains of living things that died millions of years ago.

1. **The raw material.** Coal formed from ancient land plants, ferns and trees in huge swampy forests, mostly 300–360 million years ago. Oil and gas formed from tiny sea creatures and algae (plankton) in ancient oceans.
2. **Burial.** When these living things died, they sank to the bottom of swamps or oceans and were buried by layers of mud and sand before they could rot away.
3. **Heat and pressure.** Over millions of years they were buried deeper. With no oxygen, they couldn't decay fully. The weight of the layers above squeezed and heated them.
4. **Change.** Plant material slowly turned into **peat**, then **brown coal**, then **black coal**. The sea creatures turned into liquid **crude oil** and **natural gas**, which became trapped in rock layers.

*Think of it like this:*

- **Plants + swamp + time and pressure = coal**
- **Plankton + ocean + time and pressure = oil and gas**

Because this takes millions of years, fossil fuels are **non-renewable**. We are using them up millions of times faster than they form.

## The power sources

**Non-renewable**

- [Coal](coal.md): Australia's biggest source of electricity, but closing down
- [Natural gas](natural-gas.md): quick to switch on when needed
- [Oil and diesel](oil-and-diesel.md): powers remote towns and mines
- [Nuclear](nuclear.md): huge amounts of energy from uranium, but banned in Australia

**Renewable**

- [Solar](solar.md): the cheapest new electricity in Australia
- [Wind](wind.md): Australia's second-biggest renewable source
- [Hydro](hydro.md): water flowing from dams, and "water batteries"
- [Geothermal and hydrothermal](geothermal.md): heat from deep underground
- [Biomass](biomass.md): burning plant material
- [Waste to energy](waste-to-energy.md): burning rubbish that would go to landfill
- [Tidal](tidal.md): the rise and fall of the tides
- [Wave](wave.md): the up-and-down motion of ocean waves

## Explore more

- 🖥️ [CSIRO GenCost](https://www.csiro.au/en/research/technology-space/energy/electricity-transition/GenCost): the official report on the cost of new power stations in Australia, updated every year
- 🖥️ [Open Electricity](https://explore.openelectricity.org.au/): live data showing which power sources are running in each state right now
