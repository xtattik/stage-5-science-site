# Radioactivity and nuclear reactions

<!-- syllabus-box: made by tools/syllabus_boxes.py -->
<div data-search-exclude markdown>

??? note "Syllabus mapping (Stage 5, for teachers)"

    **Reactions** (SC5-RXN-01)

    - [Describe what makes a nucleus unstable](#isotopes-and-unstable-nuclei)
    - [Write alpha and beta decay as nuclear equations](#nuclear-equations)
    - [Identify half-life as the time for half the atoms in a sample to decay](#half-life)
    - [Evaluate uses of radioisotopes in medicine, industry and environmental monitoring](#uses-of-radioisotopes)
    - [Describe nuclear fission and fusion](#fission-and-fusion)
    - [Outline environmental impacts of nuclear reactions, from raw materials to waste](#environmental-impacts-of-nuclear-power)

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80){ target="_blank" rel="noopener" } when you write a program.

</div>
<!-- /syllabus-box -->

**Some atoms have an unstable nucleus. To become more stable, the nucleus gives out radiation and turns into a different element. This is radioactive decay. Radioactive substances are used in medicine, industry and science, and nuclear reactions (fission and fusion) release huge amounts of energy.**

!!! info "Before you start"
    - The **nucleus** contains **protons** and **neutrons** (see the Stage 4 [Atoms and elements](https://stage-4-science-help.xtattik.workers.dev/chemistry/atoms-and-elements/) page).
    - The **atomic number** is the number of protons. It decides which element an atom is.
    - The **mass number** is the number of protons + neutrons.

<!-- workbook-link: managed by workbooks/build.py -->
!!! abstract "Workbook: Nuclear reactions and the Universe"
    Make your own notes as you read. The [printable workbook (PDF)](../files/workbooks/nuclear-reactions.pdf) has note scaffolds, practice questions at every level of the [rubric](../resources/rubrics.md), a self-check and answers.
<!-- /workbook-link -->

## Isotopes and unstable nuclei

Atoms of the same element always have the same number of **protons**, but can have different numbers of **neutrons**. These different versions are called **isotopes**.

We write an isotope like this: **mass number** at the top, **atomic number** at the bottom.

| Isotope | Symbol | Protons | Neutrons | Stable? |
| --- | --- | --- | --- | --- |
| Carbon-12 | ¹²₆C | 6 | 6 | Yes |
| Carbon-14 | ¹⁴₆C | 6 | 8 | **No** (radioactive) |

**number of neutrons = mass number − atomic number**

???+ example "Worked examples: protons and neutrons in an isotope"

    === "1. Follow: uranium-235"

        **Question:** How many protons and neutrons are in ²³⁵₉₂U?

        1. **Bottom number = protons:** 92.
        2. **Top number = protons + neutrons:** 235.
        3. **Subtract to find neutrons:** 235 − 92 = **143**.

        **Answer:** 92 protons and 143 neutrons

    === "2. Less help: iodine-131"

        **Question:** How many protons and neutrons are in ¹³¹₅₃I?

        - 53 protons. 131 − 53 = 78 neutrons.

    === "3. Your turn: two isotopes of cobalt"

        **Question:** Compare ⁵⁹₂₇Co and ⁶⁰₂₇Co.

        **Step 1.** How many protons does each have?

        ??? success "Check step 1"
            **27** each, so both are cobalt.

        **Step 2.** How many neutrons does each have?

        ??? success "Check step 2"
            59 − 27 = **32** and 60 − 27 = **33**.

        **Step 3.** What do we call atoms like these?

        ??? success "Check step 3"
            **Isotopes**: the same number of protons, but different numbers of neutrons.

A nucleus is **unstable** if it has:

- **too many neutrons** compared with protons (or too few), or
- **too many particles** overall: all elements heavier than lead (atomic number 82) are unstable.

An unstable nucleus gives out **radiation** to become more stable. A radioactive isotope is called a **radioisotope**.

!!! tip "Picture it: a wobbly tower"
    A tower of blocks can stand for years if it's balanced. Make it too tall, or put too many blocks on one side, and it wobbles. Sooner or later a piece falls off, and what's left is steadier.

    An unstable nucleus is like the wobbly tower. The piece that flies off is **radiation**.

**What holds it together?** Protons are all positive, so they push each other apart. A **strong nuclear force** pulls protons and neutrons together, but only over tiny distances. Neutrons help, because they add pull without adding push. Small nuclei are stable with about the same number of neutrons as protons. Bigger nuclei need extra neutrons.

| The problem | How the nucleus fixes it |
| --- | --- |
| **Too big** (more than 82 protons) | **Alpha decay**: throws out 2 protons and 2 neutrons |
| **Too many neutrons** | **Beta decay**: turns a neutron into a proton |
| **Too much energy** | **Gamma**: gives out a burst of energy |

<div class="sim"><iframe src="https://phet.colorado.edu/sims/html/build-a-nucleus/latest/build-a-nucleus_all.html" title="Build a Nucleus (PhET simulation)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🧪 <strong>Simulation: Build a Nucleus</strong>. Try this: Add protons and neutrons. Which combinations are stable and which decay? <a href="https://phet.colorado.edu/sims/html/build-a-nucleus/latest/build-a-nucleus_all.html">Open full screen</a>. (PhET Interactive Simulations, University of Colorado Boulder, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</p>

## Three types of radiation

| | Alpha (α) | Beta (β) | Gamma (γ) |
| --- | --- | --- | --- |
| What it is | 2 protons + 2 neutrons (a helium nucleus) | A fast electron, made when a neutron turns into a proton | A high-energy electromagnetic wave |
| Symbol | ⁴₂He or α | ⁰₋₁e or β | γ |
| Charge | +2 | −1 | 0 |
| Penetrating power | **Low**: stopped by paper or skin | **Medium**: stopped by a few mm of aluminium | **High**: reduced by thick lead or concrete |
| Ionising (damages cells) | **Most** | Medium | Least |

<figure markdown="span">
  ![Three arrows from a radioactive source. The alpha arrow is stopped by a sheet of paper. The beta arrow passes through paper but is stopped by aluminium. The gamma arrow passes through paper and aluminium and is only reduced by thick lead](../images/chemistry/nuclear-reactions/penetration.svg)
  <figcaption>How far each type of radiation can travel through materials.</figcaption>
</figure>

!!! misconception "Common mix-up"
    **Wrong idea:** Alpha radiation is the safest because it can't even get through paper.

    **Actually:** Alpha can't get **into** your body from outside, but if an alpha source is **breathed in or swallowed**, it is the **most** damaging, because it ionises cells very strongly at close range.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/40/Geiger_counter.jpg/960px-Geiger_counter.jpg" alt="A yellow Geiger counter with a dial and a probe on a cable" width="960" height="713" loading="lazy">
  <figcaption>A Geiger counter clicks each time it detects radiation.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Geiger_counter.jpg">Boffy b</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/5oUagoF_viQ?rel=0" title="Types Of Radiation (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Types Of Radiation</strong> (FuseSchool; 3:17)</p>

## Nuclear equations

In a nuclear equation, the **mass numbers** (top) and the **atomic numbers** (bottom) must **add up to the same** on both sides.

<figure markdown="span">
  ![Alpha decay: uranium-238 loses 2 protons and 2 neutrons and becomes thorium-234. Beta decay: in carbon-14 a neutron becomes a proton and a fast electron shoots out, leaving nitrogen-14](../images/chemistry/nuclear-reactions/alpha-beta.svg)
  <figcaption>What changes in the nucleus. (The uranium drawing is simplified: a real one has 238 particles.)</figcaption>
</figure>

### Alpha decay

The nucleus loses 2 protons and 2 neutrons, so:

- the mass number goes **down by 4**
- the atomic number goes **down by 2**, making a **new element**.

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/chemistry/alpha-decay.jpg" aria-label="Animation: uranium-238 loses an alpha particle and becomes thorium-234, with the nuclear equation built step by step.">
  <source src="../../videos/chemistry/alpha-decay.mp4" type="video/mp4">
  <a href="../../videos/chemistry/alpha-decay.mp4">Download the clip</a>
</video>

*Watch (35 s, no sound): an alpha particle breaks off a uranium-238 nucleus, and the equation is built up beside it. It's the same problem as the first worked example below. Pause it whenever you like.*

???+ example "Worked examples: alpha decay"

    === "1. Follow: uranium-238"

        **Question:** Uranium-238 gives off an alpha particle. Write the nuclear equation.

        1. **Start with what you know:** ²³⁸₉₂U → ? + ⁴₂He
        2. **Top numbers:** 238 − 4 = **234**.
        3. **Bottom numbers:** 92 − 2 = **90**.
        4. **Find element 90 on the periodic table:** thorium, Th.
        5. **Check:** top 238 = 234 + 4 ✓. Bottom 92 = 90 + 2 ✓.

        **Answer:** **²³⁸₉₂U → ²³⁴₉₀Th + ⁴₂He**

    === "2. Less help: polonium-210"

        **Question:** Polonium-210 (²¹⁰₈₄Po) gives off an alpha particle. Write the equation.

        - Top: 210 − 4 = 206. Bottom: 84 − 2 = 82, which is lead.

        **Answer:** ²¹⁰₈₄Po → ²⁰⁶₈₂Pb + ⁴₂He

    === "3. Your turn: radium-226"

        **Question:** Radium-226 (²²⁶₈₈Ra) undergoes alpha decay. Write the equation.

        **Step 1.** What is the new mass number?

        ??? success "Check step 1"
            226 − 4 = **222**

        **Step 2.** What is the new atomic number, and which element is it?

        ??? success "Check step 2"
            88 − 2 = **86**, which is radon (Rn).

        **Step 3.** Write the full equation and check it.

        ??? success "Check step 3"
            **²²⁶₈₈Ra → ²²²₈₆Rn + ⁴₂He**. Top: 226 = 222 + 4 ✓. Bottom: 88 = 86 + 2 ✓.

??? extension "Extension: Alpha Decay simulation"

    <div class="sim"><iframe src="https://phet.colorado.edu/sims/html/alpha-decay/latest/alpha-decay_all.html" title="Alpha Decay (PhET simulation)" loading="lazy" allowfullscreen></iframe></div>

    <p class="video-caption">🧪 <strong>Simulation: Alpha Decay</strong>. Try this: Watch nuclei decay one at a time, then with a big sample. Can you predict when one will decay? <a href="https://phet.colorado.edu/sims/html/alpha-decay/latest/alpha-decay_all.html">Open full screen</a>. (PhET Interactive Simulations, University of Colorado Boulder, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</p>

### Beta decay

A neutron turns into a proton and an electron. The electron shoots out as a beta particle. So:

- the mass number **stays the same**
- the atomic number goes **up by 1**, making a **new element**.

!!! note "Why does the atomic number go up?"
    The electron **doesn't** come from the shells. It's made inside the nucleus when a **neutron** turns into a **proton and an electron**. The nucleus keeps the proton, so it has one more proton than before. The total number of particles in the nucleus hasn't changed, so the mass number stays the same.

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/chemistry/beta-decay.jpg" aria-label="Animation: a neutron in carbon-14 turns into a proton and an electron, making nitrogen-14, with the nuclear equation built step by step.">
  <source src="../../videos/chemistry/beta-decay.mp4" type="video/mp4">
  <a href="../../videos/chemistry/beta-decay.mp4">Download the clip</a>
</video>

*Watch (40 s, no sound): a neutron in a carbon-14 nucleus turns into a proton and an electron. It's the same problem as the first worked example below. Pause it whenever you like.*

???+ example "Worked examples: beta decay"

    === "1. Follow: carbon-14"

        **Question:** Carbon-14 gives off a beta particle. Write the nuclear equation.

        1. **Start with what you know:** ¹⁴₆C → ? + ⁰₋₁e
        2. **Top numbers:** the electron has 0, so it stays **14**.
        3. **Bottom numbers:** goes up by 1, so 6 + 1 = **7**.
        4. **Find element 7:** nitrogen, N.
        5. **Check:** top 14 = 14 + 0 ✓. Bottom 6 = 7 + (−1) ✓.

        **Answer:** **¹⁴₆C → ¹⁴₇N + ⁰₋₁e**

    === "2. Less help: strontium-90"

        **Question:** Strontium-90 (⁹⁰₃₈Sr) gives off a beta particle. Write the equation.

        - Top stays 90. Bottom: 38 + 1 = 39, which is yttrium.

        **Answer:** ⁹⁰₃₈Sr → ⁹⁰₃₉Y + ⁰₋₁e

    === "3. Your turn: iodine-131 to xenon"

        **Question:** Iodine-131 (¹³¹₅₃I) undergoes beta decay. Write the equation.

        **Step 1.** What is the new mass number?

        ??? success "Check step 1"
            It stays **131**.

        **Step 2.** What is the new atomic number and element?

        ??? success "Check step 2"
            53 + 1 = **54**, which is xenon (Xe).

        **Step 3.** Write the equation and check it.

        ??? success "Check step 3"
            **¹³¹₅₃I → ¹³¹₅₄Xe + ⁰₋₁e**. Bottom: 53 = 54 + (−1) ✓.

**Gamma** radiation is often given out at the same time. It has no mass and no charge, so it **doesn't change** the numbers.

## Half-life

Radioactive decay is **random**: you can't predict when one particular nucleus will decay. But for a large number of atoms, there's a reliable pattern.

**Half-life** is the time it takes for **half** of the radioactive atoms in a sample to decay.

!!! tip "Picture it: flipping coins"
    Put 64 coins on a table. Flip them all and take away every one that lands on heads. About half are left. Flip again, and about half of **those** go.

    You can't predict any single coin, but you can predict the crowd. Each round of flips is one **half-life**.

<figure markdown="span">
  ![Five boxes of atoms. 64 radioactive atoms at the start, then 32, 16, 8 and 4 after each half-life](../images/chemistry/nuclear-reactions/half-life-atoms.svg)
  <figcaption>Red atoms are still radioactive. Grey atoms have decayed.</figcaption>
</figure>

!!! misconception "Common mix-up"
    **Wrong idea:** If half decays in one half-life, then all of it is gone after two.

    **Actually:** Each half-life removes half of **what's left**. After two half-lives, a quarter remains, then an eighth, then a sixteenth.

<figure markdown="span">
  ![A decay curve. The amount of radioactive atoms starts at 100 percent, falls to 50 percent after one half-life, 25 percent after two half-lives, 12.5 percent after three and 6.25 percent after four. The curve gets flatter but never reaches zero](../images/chemistry/nuclear-reactions/half-life.svg)
  <figcaption>After every half-life, half of the remaining radioactive atoms have decayed.</figcaption>
</figure>

<video class="clip" controls playsinline preload="none" width="1920" height="1080" poster="../../videos/chemistry/half-life.jpg" aria-label="Animation: 80 grams of iodine-131 halves three times in 24 days, leaving 10 grams, while a decay graph is drawn.">
  <source src="../../videos/chemistry/half-life.mp4" type="video/mp4">
  <a href="../../videos/chemistry/half-life.mp4">Download the clip</a>
</video>

*Watch (45 s, no sound): 80 g of iodine-131 halves again and again. It's the same question as the first worked example below. Pause it whenever you like.*

???+ example "Worked examples: half-life problems"

    === "1. Follow: how much is left?"

        **Question:** Iodine-131 has a half-life of 8 days. A hospital has 80 g. How much is left after 24 days?

        1. **How many half-lives have passed?** 24 ÷ 8 = **3**.
        2. **Halve it 3 times:**

            | Half-lives | 0 | 1 | 2 | 3 |
            | --- | --- | --- | --- | --- |
            | Days | 0 | 8 | 16 | 24 |
            | Mass left (g) | 80 | 40 | 20 | **10** |

        **Answer:** 10 g of iodine-131 is left.

    === "2. Less help: how old is it?"

        **Question:** A bone has 25% of its original carbon-14. The half-life is 5700 years. How old is it?

        - 100% → 50% → 25% is **2** half-lives.
        - 2 × 5700 = 11 400

        **Answer:** about 11 400 years old

    === "3. Your turn: find the half-life"

        **Question:** A sample drops from 120 counts per second to 15 counts per second in 18 hours. What is its half-life?

        **Step 1.** Halve 120 until you reach 15. How many steps is that?

        ??? success "Check step 1"
            120 → 60 → 30 → 15 is **3** half-lives.

        **Step 2.** 3 half-lives took 18 hours. How long is one?

        ??? success "Check step 2"
            18 ÷ 3 = **6 hours**

### Reading a half-life from a graph

1. Find the starting amount on the vertical axis. Halve it.
2. Go across to the curve, then straight down to the time axis. That time is **one half-life**.
3. Check it: halve again and see if it takes the same time.

Half-lives vary hugely: technetium-99m is about 6 hours, carbon-14 is about 5700 years, and uranium-238 is about 4.5 billion years.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/IDkNlU7zKYU?rel=0" title="Half life (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Half life</strong> (FuseSchool; 4:54)</p>

!!! tip "Try it: Half-life Lab"
    New to half-life? Start with the **[walkthrough](https://classroom-sims.xtattik.workers.dev/half-life-lab/){target="_blank" rel="noopener"}**. Then **[shake 100 coins](https://classroom-sims.xtattik.workers.dev/half-life-lab/?mode=shake){target="_blank" rel="noopener"}** and see a decay curve appear, and **[predict and test](https://classroom-sims.xtattik.workers.dev/half-life-lab/?mode=predict){target="_blank" rel="noopener"}** which atom goes first and when they are all gone. When you are ready, try the **[half-life questions](https://classroom-sims.xtattik.workers.dev/half-life-lab/?mode=numbers){target="_blank" rel="noopener"}**, with hints.

## Uses of radioisotopes

| Area | Use | Why that isotope suits it |
| --- | --- | --- |
| **Medicine** | **Tracers:** technetium-99m is injected and a gamma camera follows where it goes, to find blockages, cancers or broken bones. | Gamma escapes the body to be detected; short half-life (6 hours) means it doesn't stay long. |
| **Medicine** | **Radiotherapy:** beams of gamma rays (or other radiation) kill cancer cells. Iodine-131 treats thyroid cancer. | High energy radiation kills cells; aimed carefully at the tumour. |
| **Industry** | **Smoke detectors** use americium-241, an alpha source. Smoke blocks the alpha particles and sets off the alarm. | Alpha is easily blocked by smoke and can't escape the detector. |
| **Industry** | **Sterilising** medical equipment and some foods with gamma rays. | Gamma kills bacteria and passes through packaging. |
| **Industry** | **Thickness gauges** measure paper or metal sheets as they're made. | Beta is partly absorbed, so the amount getting through depends on thickness. |
| **Environment** | **Carbon dating:** living things take in carbon-14. After death, it decays, so measuring what's left tells us the age of bones, wood or charcoal up to about 50 000 years old. | Half-life of about 5700 years suits human timescales. |
| **Environment** | **Tracing** water flow, leaks in pipes, and how pollutants move through soil and groundwater. | Small amounts can be detected easily. |

### How to choose the right radioisotope

Ask two questions.

1. **Which radiation?** Does it need to get **out** of the body or the package (gamma), be partly blocked (beta), or stay close (alpha)?
2. **Which half-life?** For the body, **short** is safer: long enough to do the scan, then gone. For a device that must work for years, such as a smoke detector, it should be **long**.

???+ example "Worked examples: justifying a radioisotope"

    === "1. Follow: a brain scan"

        **Question:** Which is best for a brain scan? **P:** alpha, half-life 5 hours. **Q:** gamma, half-life 6 hours. **R:** gamma, half-life 30 years.

        1. **Radiation:** the camera is outside the body, so the radiation must pass through the skull. Only **gamma** can. That rules out P.
        2. **Half-life:** it should be gone soon after the scan. R would stay in the body for decades. That rules out R.

        **Answer:** **Q**. Its gamma rays can be detected outside the body, and 6 hours is long enough for the scan but short enough to limit the dose.

    === "2. Less help: checking paper thickness"

        **Question:** Which is best for checking the thickness of paper in a factory: alpha, beta or gamma?

        - Alpha is stopped completely by paper. Gamma goes straight through it.
        - **Beta** is partly absorbed, so a small change in thickness changes the reading. It also needs a **long** half-life so the source doesn't have to be replaced often.

    === "3. Your turn: a leaking pipe"

        **Question:** Engineers want to find a leak in a water pipe buried 1 m underground. Choose a type of radiation and a half-life: seconds, days or thousands of years.

        **Step 1.** Which radiation can get through the soil to a detector above?

        ??? success "Check step 1"
            **Gamma.** Alpha and beta would be absorbed.

        **Step 2.** Which half-life suits it, and why?

        ??? success "Check step 2"
            **Days.** That's long enough to find the leak, but it soon decays, so the water and soil aren't radioactive for long.

Most of Australia's nuclear medicine is made in the **OPAL research reactor** at Lucas Heights in Sydney, run by ANSTO (the Australian Nuclear Science and Technology Organisation).

!!! tip "Try it: Choose the isotope"
    In **[Choose the isotope](https://classroom-sims.xtattik.workers.dev/half-life-lab/?mode=choose){target="_blank" rel="noopener"}**, pick a radioisotope for each job by its half-life and its type of radiation, and see what goes wrong with a poor choice.

## Fission and fusion

| | Nuclear fission | Nuclear fusion |
| --- | --- | --- |
| What happens | A **large** nucleus (such as uranium-235) is hit by a neutron and **splits** into two smaller nuclei. | Two **small** nuclei (such as hydrogen isotopes) **join** to make a larger nucleus (helium). |
| Extra products | 2 or 3 more neutrons, which can split more nuclei: a **chain reaction**. | — |
| Energy | Huge amounts | Even more per kilogram of fuel |
| Where | Nuclear power stations, nuclear weapons | **The Sun and other stars**; experimental reactors on Earth |
| Waste | Radioactive waste that lasts thousands of years | Very little long-lasting waste |

<figure markdown="span">
  ![Fission: a neutron splits a uranium-235 nucleus into two smaller nuclei, energy and three neutrons, which split three more nuclei. Fusion: two hydrogen nuclei join to make helium, a neutron and energy](../images/chemistry/nuclear-reactions/fission-fusion.svg)
  <figcaption>Fission splits big nuclei and can set off a chain reaction. Fusion joins small nuclei, as in the Sun.</figcaption>
</figure>

In both, a tiny amount of **mass is turned into a huge amount of energy**. One kilogram of uranium fuel can produce as much energy as burning thousands of tonnes of coal.

Scientists have been working for decades to build fusion power stations. Fusion needs temperatures of millions of degrees, which makes it very hard to control.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/D91T-B-PVE0?rel=0" title="What Is Nuclear Fission? (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>What Is Nuclear Fission?</strong> (FuseSchool; 2:59)</p>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/204l3wqs6OY?rel=0" title="Nuclear Fusion (FuseSchool)" loading="lazy" allowfullscreen></iframe></div>

<p class="video-caption">🎥 <strong>Nuclear Fusion</strong> (FuseSchool; 4:47)</p>

## Environmental impacts of nuclear power

Think about the whole process, from raw materials to waste.

| Stage | Impacts |
| --- | --- |
| **Mining uranium** | Australia has the world's largest known uranium reserves and is a major exporter. Mining disturbs land, uses lots of water, and leaves radioactive tailings (waste rock) that must be stored safely for a very long time. |
| **Power generation** | **No carbon dioxide** while running, so it doesn't add to climate change. But accidents, though rare, can be very serious, as at Chernobyl (1986) and Fukushima (2011), where radioactive material was released. |
| **Waste** | Used fuel stays dangerously radioactive for **thousands of years**. It must be stored safely and isolated from people and groundwater. Finding sites that communities accept is difficult. |

Australia currently has no nuclear power stations. Whether it should is debated, and is a good topic for an evidence-based argument.

| For nuclear power in Australia | Against nuclear power in Australia |
| --- | --- |
| Very little carbon dioxide while running | Takes many years and a lot of money to build |
| Works day and night, in any weather | Waste must be stored safely for thousands of years |
| Australia has a lot of uranium | Solar and wind are already cheaper to build here |
| Uses a small area of land | Accidents are rare but can be very serious |

??? extension "Extension: E = mc²"

    Albert Einstein's equation **E = mc²** explains where nuclear energy comes from. E is energy (joules), m is mass (kilograms) and c is the speed of light (3 × 10⁸ m/s). Because c² is so enormous (9 × 10¹⁶), even a tiny loss of mass releases a huge amount of energy. If you add up the masses of the products of fission or fusion, they are slightly **less** than the mass of the reactants. That "missing" mass has become energy.

<figure class="photo">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/70/Cooling_tower_of_the_G%C3%B6sgen_Nuclear_Power_Plant%2C_close_view%2C_D%C3%A4niken%2C_Solothurn.jpg/960px-Cooling_tower_of_the_G%C3%B6sgen_Nuclear_Power_Plant%2C_close_view%2C_D%C3%A4niken%2C_Solothurn.jpg" alt="A large cooling tower releasing white water vapour" width="960" height="640" loading="lazy">
  <figcaption>A nuclear power plant cooling tower in Switzerland. The cloud is water vapour, not smoke.<br><span class="credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:Cooling_tower_of_the_G%C3%B6sgen_Nuclear_Power_Plant%2C_close_view%2C_D%C3%A4niken%2C_Solothurn.jpg">Christian David</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, via Wikimedia Commons</span></figcaption>
</figure>

## Test yourself

One question for each level of the topic [rubric](../resources/rubrics.md). Answer it before you open the answer. The [workbook](../resources/workbooks.md) has many more.

1. **Emerging.** Name one use of radiation in medicine and one use at home or in industry.

    ??? success "Answer 1"
        **Medicine:** scans using a tracer, or treating cancer. **Home or industry:** smoke detectors, sterilising equipment or checking thickness.

2. **Developing.** Describe the difference between alpha and beta particles, and say what stops each one.

    ??? success "Answer 2"
        An **alpha** particle is 2 protons and 2 neutrons, and paper or skin stops it. A **beta** particle is a fast electron, and a few millimetres of aluminium stops it.

3. **Competent.** A sample of 200 g has a half-life of 3 days. How much is left after 9 days?

    ??? success "Answer 3"
        9 ÷ 3 = 3 half-lives. 200 → 100 → 50 → **25 g**.

4. **Proficient.** Complete the equation and name the type of decay: ²⁴¹₉₅Am → ²³⁷₉₃Np + ?

    ??? success "Answer 4"
        Top: 241 − 237 = 4. Bottom: 95 − 93 = 2. The missing particle is **⁴₂He**, so it's **alpha decay**.

5. **Mastery.** "Australia should build nuclear power stations." Evaluate this statement in one paragraph. Use at least two points on each side.

    ??? success "Answer 5"
        A strong answer uses evidence on both sides, then makes a judgement. For example: nuclear power makes very little carbon dioxide while running and works in any weather. However, stations take many years to build, cost more than solar and wind, and make waste that stays dangerous for thousands of years. Overall, Australia might cut emissions faster with renewables and storage, although nuclear could still suit countries with less sun and wind. **Either judgement is fine if the evidence supports it.**

## Key words

| Term | Meaning |
| --- | --- |
| Isotope | Atoms of the same element with different numbers of neutrons. |
| Radioisotope | A radioactive isotope with an unstable nucleus. |
| Radioactive decay | When an unstable nucleus gives out radiation and changes. |
| Alpha particle | 2 protons and 2 neutrons given out by a nucleus. |
| Beta particle | A fast electron given out when a neutron becomes a proton. |
| Gamma ray | High-energy electromagnetic radiation from a nucleus. |
| Ionising radiation | Radiation that can knock electrons off atoms and damage cells. |
| Nuclear equation | An equation showing a nuclear change, with mass and atomic numbers balanced. |
| Half-life | The time for half of the radioactive atoms in a sample to decay. |
| Tracer | A radioisotope followed through the body or environment. |
| Fission | Splitting a large nucleus into smaller ones, releasing energy. |
| Fusion | Joining small nuclei into a larger one, releasing energy. |
| Chain reaction | When neutrons from fission go on to cause more fission. |
