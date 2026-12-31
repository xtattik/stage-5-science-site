# Stage 5 syllabus map

Source: NESA Science 7-10 Syllabus (2023), Stage 5 outcomes and content,
https://curriculum.nsw.edu.au/learning-areas/science/science-7-10-2023/content/stage-5/fa9f532d80 (and the other Stage 5 focus areas). Fetched 2026-12-14.
Content points are paraphrased, not quoted, and the codes are our own (the syllabus does not number content points).

The site is organised by branch, not by focus area, so each point is mapped to the page that teaches it.

**Audience:** the core text of every page is written for students working at D-C and lower B. All syllabus content is mandatory, so nothing is cut: harder points (marked ⚠) get worked examples, diagrams and short steps in the core text, and anything deeper goes in a collapsible `??? extension` box.

## Outcomes

- **SC5-WS-01..08**: Working scientifically: observing, questioning and predicting, planning, conducting, processing, analysing, problem-solving, communicating (paraphrased)
- **SC5-EGY-01**: evaluates current and alternative energy use (ethics, sustainability) (paraphrased)
- **SC5-DIS-01**: explains how understanding causes of disease helps prevent and manage its spread (paraphrased)
- **SC5-MAT-01**: assesses uses of materials from their physical and chemical properties (paraphrased)
- **SC5-ENV-01**: analyses the impact of human activity on the natural world (paraphrased)
- **SC5-GEV-01**: relates the diversity of living things to the theory of evolution (paraphrased)
- **SC5-GEV-02**: explains how DNA passes on heritable traits and can be changed by genetic technologies (paraphrased)
- **SC5-RXN-01**: describes a range of reaction types (paraphrased)
- **SC5-RXN-02**: explains factors that affect reaction rate (paraphrased)
- **SC5-WAM-01**: describes features and uses of different waves (paraphrased)
- **SC5-WAM-02**: explains motion using Newton's laws (paraphrased)
- **SC5-DA2-01**: assesses the use of scientific knowledge and data in evidence-based decisions and checking claims (paraphrased)

## Where each point is taught

The source is [syllabus-map.yaml](syllabus-map.yaml). Edit that file, then run `python tools/syllabus_boxes.py`. It writes this table and the closed "Syllabus mapping" box on each page.

<!-- table: made by tools/syllabus_boxes.py -->
191 points: 191 covered, 0 partly covered, 0 not on the site. 32 are marked *(practical)*: the site has the background, and students do the activity in class. ⚠ marks a point that needs extra scaffolding.

### Working scientifically

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| WS-01 | Select and use equipment correctly, including digital tools, to make accurate measurements *(practical)* | SC5-WS-01 | [skills/using-equipment](https://stage-5-science-help.xtattik.workers.dev/skills/using-equipment/#comparing-measuring-devices) |
| WS-02 | Make a series of precise observations *(practical)* | SC5-WS-01 | [skills/using-equipment](https://stage-5-science-help.xtattik.workers.dev/skills/using-equipment/#measuring-liquid-volume) |
| WS-03 | Write questions or hypotheses that can be tested scientifically | SC5-WS-02 | [skills/proposing](https://stage-5-science-help.xtattik.workers.dev/skills/proposing/#hypotheses-and-predictions) |
| WS-04 | Predict outcomes from observations and scientific knowledge | SC5-WS-02 | [skills/proposing](https://stage-5-science-help.xtattik.workers.dev/skills/proposing/#making-predictions-from-knowledge) |
| WS-05 | Describe the purpose of an investigation | SC5-WS-03 | [skills/planning](https://stage-5-science-help.xtattik.workers.dev/skills/planning/), [skills/proposing](https://stage-5-science-help.xtattik.workers.dev/skills/proposing/#writing-your-aim) |
| WS-06 | Explain variables and experimental controls in a valid investigation | SC5-WS-03 | [skills/planning](https://stage-5-science-help.xtattik.workers.dev/skills/planning/#variables) |
| WS-07 | Decide what type of data an investigation needs | SC5-WS-03 | [skills/planning](https://stage-5-science-help.xtattik.workers.dev/skills/planning/#what-type-of-data-do-you-need) |
| WS-08 | Choose and explain methods (fieldwork, lab work) that give reliable data | SC5-WS-03 | [skills/planning](https://stage-5-science-help.xtattik.workers.dev/skills/planning/#lab-work-or-fieldwork) |
| WS-09 | Identify risks, consider ethical issues and choose suitable materials and technology | SC5-WS-03 | [skills/planning](https://stage-5-science-help.xtattik.workers.dev/skills/planning/#ethics-in-investigations) |
| WS-10 | Change an investigation when new evidence appears | SC5-WS-03 | [skills/planning](https://stage-5-science-help.xtattik.workers.dev/skills/planning/#changing-an-investigation-when-new-evidence-appears) |
| WS-11 | Use safe work practices and manage risks | SC5-WS-04 | [skills/lab-safety](https://stage-5-science-help.xtattik.workers.dev/skills/lab-safety/#handling-hot-equipment), [skills/planning](https://stage-5-science-help.xtattik.workers.dev/skills/planning/#planning-for-safety) |
| WS-12 | Assemble and use equipment to carry out the investigation *(practical)* | SC5-WS-04 | [skills/performing](https://stage-5-science-help.xtattik.workers.dev/skills/performing/#get-ready-checklist) |
| WS-13 | Follow the procedure, and notice and respond to errors *(practical)* | SC5-WS-04 | [skills/performing](https://stage-5-science-help.xtattik.workers.dev/skills/performing/#noticing-and-responding-to-errors) |
| WS-14 | Collect and record data accurately and systematically *(practical)* | SC5-WS-04 | [skills/performing](https://stage-5-science-help.xtattik.workers.dev/skills/performing/#recording-your-results) |
| WS-15 | Find information in reliable secondary sources and reference them in an accepted style | SC5-WS-04 | [skills/presenting](https://stage-5-science-help.xtattik.workers.dev/skills/presenting/#acknowledging-your-sources) |
| WS-16 | Organise data with graphs, keys, models, diagrams, tables and spreadsheets | SC5-WS-05 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#graphing) |
| WS-17 | Extract information from texts, diagrams, flow charts, tables, databases, graphs and media | SC5-WS-05 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#describing-a-trend) |
| WS-18 | Calculate descriptive statistics using SI units | SC5-WS-05 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#averages-and-other-calculations), [skills/statistics](https://stage-5-science-help.xtattik.workers.dev/skills/statistics/#choose-the-right-average) |
| WS-19 | Identify data that supports or refutes a hypothesis or proposed solution | SC5-WS-05 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#does-the-data-support-or-refute-the-hypothesis) |
| WS-20 | Describe ways to improve the quality of data | SC5-WS-05 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#improving-the-quality-of-data) |
| WS-21 | Describe patterns, trends and inconsistencies in data | SC5-WS-06 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#describing-a-trend) |
| WS-22 | Describe relationships between variables | SC5-WS-06 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#describing-a-trend), [skills/statistics](https://stage-5-science-help.xtattik.workers.dev/skills/statistics/#are-two-things-related) |
| WS-23 | Assess the validity and reliability of first-hand data | SC5-WS-06 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#can-we-trust-our-results) |
| WS-24 | ⚠ Interpolate and extrapolate from graphs to make predictions | SC5-WS-06 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#interpolating-and-extrapolating) |
| WS-25 | Draw conclusions consistent with the evidence | SC5-WS-06 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#conclusion) |
| WS-26 | ⚠ Combine data and information into evidence-based arguments | SC5-WS-06 | [skills/presenting](https://stage-5-science-help.xtattik.workers.dev/skills/presenting/#evidence-based-arguments) |
| WS-27 | ⚠ Evaluate conclusions, including uncertainty and other possible explanations | SC5-WS-06 | [skills/processing](https://stage-5-science-help.xtattik.workers.dev/skills/processing/#uncertainty-and-other-explanations) |
| WS-28 | Judge the validity of information from secondary sources | SC5-WS-06 | [skills/problem-solving](https://stage-5-science-help.xtattik.workers.dev/skills/problem-solving/#judging-secondary-sources) |
| WS-29 | Choose and use strategies to solve a problem | SC5-WS-07 | [skills/problem-solving](https://stage-5-science-help.xtattik.workers.dev/skills/problem-solving/#the-problem-solving-cycle) |
| WS-30 | Develop criteria to judge solutions to a problem | SC5-WS-07 | [skills/problem-solving](https://stage-5-science-help.xtattik.workers.dev/skills/problem-solving/#developing-criteria-and-assessing-solutions) |
| WS-31 | Assess proposed solutions against the criteria | SC5-WS-07 | [skills/problem-solving](https://stage-5-science-help.xtattik.workers.dev/skills/problem-solving/#developing-criteria-and-assessing-solutions) |
| WS-32 | Use cause and effect and models to explain and predict | SC5-WS-07 | [skills/problem-solving](https://stage-5-science-help.xtattik.workers.dev/skills/problem-solving/#using-cause-and-effect-and-models) |
| WS-33 | Evaluate different approaches to solving problems | SC5-WS-07 | [skills/problem-solving](https://stage-5-science-help.xtattik.workers.dev/skills/problem-solving/#evaluating-different-approaches) |
| WS-34 | Evaluate claims using scientific knowledge and investigation findings | SC5-WS-07 | [skills/problem-solving](https://stage-5-science-help.xtattik.workers.dev/skills/problem-solving/#evaluating-claims-with-evidence) |
| WS-35 | Present scientific arguments with evidence and correct terminology for the audience | SC5-WS-08 | [skills/presenting](https://stage-5-science-help.xtattik.workers.dev/skills/presenting/#evidence-based-arguments) |
| WS-36 | Write texts that report investigations, explain theories, argue and evaluate findings | SC5-WS-08 | [skills/presenting](https://stage-5-science-help.xtattik.workers.dev/skills/presenting/#types-of-scientific-texts) |
| WS-37 | ⚠ Recognise how scientific texts position the reader to accept their view | SC5-WS-08 | [skills/presenting](https://stage-5-science-help.xtattik.workers.dev/skills/presenting/#how-texts-position-the-reader) |

### Energy

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| EGY-01 | Use the law of conservation of energy, with calculations, for transfers and transformations in a closed system | SC5-EGY-01 | [physics/energy](https://stage-5-science-help.xtattik.workers.dev/physics/energy/#the-law-of-conservation-of-energy) |
| EGY-02 | Explain efficiency in energy transfers | SC5-EGY-01 | [physics/energy](https://stage-5-science-help.xtattik.workers.dev/physics/energy/#efficiency) |
| EGY-03 | Explain how to improve energy efficiency | SC5-EGY-01 | [physics/energy](https://stage-5-science-help.xtattik.workers.dev/physics/energy/#improving-energy-efficiency) |
| EGY-04 | Identify different types of energy sources | SC5-EGY-01 | [physics/energy-sources](https://stage-5-science-help.xtattik.workers.dev/physics/energy-sources/#types-of-energy-sources) |
| EGY-05 | Describe how electricity is produced from different sources | SC5-EGY-01 | [physics/energy-sources](https://stage-5-science-help.xtattik.workers.dev/physics/energy-sources/#how-electricity-is-generated), [physics/power-sources/index](https://stage-5-science-help.xtattik.workers.dev/physics/power-sources/) |
| EGY-06 | Evaluate renewable and non-renewable sources for electricity (efficiency, cost, technology) | SC5-EGY-01 | [physics/energy-sources](https://stage-5-science-help.xtattik.workers.dev/physics/energy-sources/#comparing-energy-sources), [physics/power-sources/index](https://stage-5-science-help.xtattik.workers.dev/physics/power-sources/) |
| EGY-07 | Identify the parts of a complete circuit | SC5-EGY-01 | [physics/electrical-circuits](https://stage-5-science-help.xtattik.workers.dev/physics/electrical-circuits/#what-makes-a-complete-circuit) |
| EGY-08 | Build circuits with several components and draw circuit diagrams *(practical)* | SC5-EGY-01 | [physics/electrical-circuits](https://stage-5-science-help.xtattik.workers.dev/physics/electrical-circuits/#drawing-circuit-diagrams) |
| EGY-09 | Measure and compare voltage and current in series and parallel circuits *(practical)* | SC5-EGY-01 | [physics/electrical-circuits](https://stage-5-science-help.xtattik.workers.dev/physics/electrical-circuits/#series-and-parallel-circuits) |
| EGY-10 | ⚠ Investigate the relationship between voltage, current and resistance (Ohm's law, V = IR) *(practical)* | SC5-EGY-01 | [physics/electrical-circuits](https://stage-5-science-help.xtattik.workers.dev/physics/electrical-circuits/#ohms-law) |
| EGY-11 | Compare energy transformed over time in circuits or appliances *(practical)* | SC5-EGY-01 | [physics/electrical-circuits](https://stage-5-science-help.xtattik.workers.dev/physics/electrical-circuits/#energy-and-power-in-circuits) |
| EGY-12 | Investigate energy star ratings of appliances and how they are decided *(practical)* | SC5-EGY-01 | [physics/electrical-circuits](https://stage-5-science-help.xtattik.workers.dev/physics/electrical-circuits/#energy-ratings) |
| EGY-13 | Evaluate ways to make current energy use better | SC5-EGY-01 | [physics/energy-sources](https://stage-5-science-help.xtattik.workers.dev/physics/energy-sources/#using-energy-better) |
| EGY-14 | Use data to find past trends in energy use and predict future demand (state, national, global) | SC5-EGY-01 | [physics/energy-sources](https://stage-5-science-help.xtattik.workers.dev/physics/energy-sources/#reading-trends-and-making-predictions) |
| EGY-15 | Explain why alternative energy sources are being developed | SC5-EGY-01 | [physics/energy-sources](https://stage-5-science-help.xtattik.workers.dev/physics/energy-sources/#why-we-are-developing-alternative-energy-sources) |
| EGY-16 | In context: use data and research to evaluate alternative energy sources for meeting global demand | SC5-EGY-01 | [physics/energy-sources](https://stage-5-science-help.xtattik.workers.dev/physics/energy-sources/#weighing-up-a-source-for-a-place), [physics/power-sources/index](https://stage-5-science-help.xtattik.workers.dev/physics/power-sources/) |

### Disease

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| DIS-01 | Identify why stable internal conditions matter in the body | SC5-DIS-01 | [biology/coordination-and-homeostasis](https://stage-5-science-help.xtattik.workers.dev/biology/coordination-and-homeostasis/#why-the-body-needs-stable-conditions) |
| DIS-02 | Investigate an organism's response to a stimulus *(practical)* | SC5-DIS-01 | [biology/coordination-and-homeostasis](https://stage-5-science-help.xtattik.workers.dev/biology/coordination-and-homeostasis/#stimulus-and-response) |
| DIS-03 | Identify the role of feedback loops in homeostasis | SC5-DIS-01 | [biology/coordination-and-homeostasis](https://stage-5-science-help.xtattik.workers.dev/biology/coordination-and-homeostasis/#feedback-loops) |
| DIS-04 | Compare the nervous and endocrine systems | SC5-DIS-01 | [biology/coordination-and-homeostasis](https://stage-5-science-help.xtattik.workers.dev/biology/coordination-and-homeostasis/#nervous-and-endocrine-systems-compared) |
| DIS-05 | Describe how the nervous and endocrine systems coordinate responses to stimuli | SC5-DIS-01 | [biology/coordination-and-homeostasis](https://stage-5-science-help.xtattik.workers.dev/biology/coordination-and-homeostasis/#working-together-fight-or-flight) |
| DIS-06 | Distinguish infectious and non-infectious diseases | SC5-DIS-01 | [biology/disease](https://stage-5-science-help.xtattik.workers.dev/biology/disease/#two-kinds-of-disease) |
| DIS-07 | Identify causes of infectious and non-infectious diseases | SC5-DIS-01 | [biology/disease](https://stage-5-science-help.xtattik.workers.dev/biology/disease/#causes-of-infectious-disease-pathogens) |
| DIS-08 | Compare epidemics, endemics and pandemics | SC5-DIS-01 | [biology/disease](https://stage-5-science-help.xtattik.workers.dev/biology/disease/#epidemics-endemics-and-pandemics) |
| DIS-09 | Investigate data on a common non-infectious disease in Australia | SC5-DIS-01 | [biology/disease](https://stage-5-science-help.xtattik.workers.dev/biology/disease/#a-non-infectious-disease-in-australia-type-2-diabetes) |
| DIS-10 | Model how infectious diseases spread *(practical)* | SC5-DIS-01 | [biology/disease](https://stage-5-science-help.xtattik.workers.dev/biology/disease/#modelling-how-diseases-spread) |
| DIS-11 | Identify how the body keeps pathogens out and responds to those that get in | SC5-DIS-01 | [biology/immunity-and-prevention](https://stage-5-science-help.xtattik.workers.dev/biology/immunity-and-prevention/#layer-1-keeping-pathogens-out) |
| DIS-12 | Outline how a vaccine makes the body produce antibodies | SC5-DIS-01 | [biology/immunity-and-prevention](https://stage-5-science-help.xtattik.workers.dev/biology/immunity-and-prevention/#how-vaccines-work) |
| DIS-13 | Describe ways to reduce non-infectious disease | SC5-DIS-01 | [biology/immunity-and-prevention](https://stage-5-science-help.xtattik.workers.dev/biology/immunity-and-prevention/#reducing-the-risk-of-non-infectious-disease) |
| DIS-14 | Assess ways to reduce the spread of infectious disease | SC5-DIS-01 | [biology/immunity-and-prevention](https://stage-5-science-help.xtattik.workers.dev/biology/immunity-and-prevention/#reducing-the-spread-of-infectious-disease) |
| DIS-15 | Investigate Aboriginal and/or Torres Strait Islander Peoples' use of plants to prevent or control disease | SC5-DIS-01 | [biology/immunity-and-prevention](https://stage-5-science-help.xtattik.workers.dev/biology/immunity-and-prevention/#aboriginal-and-torres-strait-islander-peoples-use-of-plants) |
| DIS-16 | Analyse immunisation data for trends and write up conclusions | SC5-DIS-01 | [biology/immunity-and-prevention](https://stage-5-science-help.xtattik.workers.dev/biology/immunity-and-prevention/#investigating-immunisation-data) |
| DIS-17 | In context: Australian technology developed to address disease, disorders or trauma | SC5-DIS-01 | [biology/immunity-and-prevention](https://stage-5-science-help.xtattik.workers.dev/biology/immunity-and-prevention/#in-context-australian-medical-technology) |

### Materials

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| MAT-01 | Identify that Australia's extracted minerals and resources are finite | SC5-MAT-01 | [earth-and-space/resources](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/resources/#finite-resources) |
| MAT-02 | Investigate products made from Australian minerals and resources | SC5-MAT-01 | [earth-and-space/resources](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/resources/#australian-resources-and-the-products-made-from-them) |
| MAT-03 | Explain how Aboriginal and Torres Strait Islander Peoples used minerals and resources | SC5-MAT-01 | [earth-and-space/resources](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/resources/#aboriginal-and-torres-strait-islander-peoples-use-of-minerals-and-resources), [earth-and-space/resources](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/resources/#investigation-what-was-ground-on-this-stone) |
| MAT-04 | Evaluate the environmental impact of extracting and using one resource, as a written report | SC5-MAT-01 | [earth-and-space/resources](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/resources/#evaluating-the-impact-of-extracting-a-resource) |
| MAT-05 | ⚠ Use valency to describe how many electrons an atom gains, loses or shares | SC5-MAT-01 | [chemistry/atoms-and-bonding](https://stage-5-science-help.xtattik.workers.dev/chemistry/atoms-and-bonding/#valency) |
| MAT-06 | Explain noble gas configuration and its role in bonding | SC5-MAT-01 | [chemistry/atoms-and-bonding](https://stage-5-science-help.xtattik.workers.dev/chemistry/atoms-and-bonding/#why-atoms-bond-the-noble-gases) |
| MAT-07 | Describe ionic, covalent and metallic bonds | SC5-MAT-01 | [chemistry/atoms-and-bonding](https://stage-5-science-help.xtattik.workers.dev/chemistry/atoms-and-bonding/#three-types-of-bonding) |
| MAT-08 | Use models to describe how cations and anions form | SC5-MAT-01 | [chemistry/atoms-and-bonding](https://stage-5-science-help.xtattik.workers.dev/chemistry/atoms-and-bonding/#ions-cations-and-anions) |
| MAT-09 | Recognise that some elements exist as diatomic molecules | SC5-MAT-01 | [chemistry/atoms-and-bonding](https://stage-5-science-help.xtattik.workers.dev/chemistry/atoms-and-bonding/#covalent-bonding-non-metal-non-metal) |
| MAT-10 | ⚠ Write formulas for common ionic compounds and covalent molecules | SC5-MAT-01 | [chemistry/formulas-and-naming](https://stage-5-science-help.xtattik.workers.dev/chemistry/formulas-and-naming/#writing-ionic-formulas-balance-the-charges) |
| MAT-11 | Compare properties of ionic, covalent and metallic substances and link them to uses | SC5-MAT-01 | [chemistry/atoms-and-bonding](https://stage-5-science-help.xtattik.workers.dev/chemistry/atoms-and-bonding/#properties-and-uses) |
| MAT-12 | Distinguish organic and inorganic compounds | SC5-MAT-01 | [chemistry/organic-chemistry](https://stage-5-science-help.xtattik.workers.dev/chemistry/organic-chemistry/#organic-and-inorganic-compounds) |
| MAT-13 | Describe how hydrocarbons are separated from crude oil, and their uses | SC5-MAT-01 | [chemistry/organic-chemistry](https://stage-5-science-help.xtattik.workers.dev/chemistry/organic-chemistry/#fractional-distillation) |
| MAT-14 | ⚠ Use IUPAC rules to name simple organic compounds | SC5-MAT-01 | [chemistry/organic-chemistry](https://stage-5-science-help.xtattik.workers.dev/chemistry/organic-chemistry/#iupac-names) |
| MAT-15 | ⚠ Identify and draw the structures of alkanes C1 to C8 | SC5-MAT-01 | [chemistry/organic-chemistry](https://stage-5-science-help.xtattik.workers.dev/chemistry/organic-chemistry/#drawing-alkanes) |
| MAT-16 | Compare complete and incomplete combustion of hydrocarbons (products and energy) | SC5-MAT-01 | [chemistry/organic-chemistry](https://stage-5-science-help.xtattik.workers.dev/chemistry/organic-chemistry/#combustion-of-hydrocarbons) |
| MAT-17 | Research how uses of hydrocarbons have changed over time | SC5-MAT-01 | [chemistry/organic-chemistry](https://stage-5-science-help.xtattik.workers.dev/chemistry/organic-chemistry/#how-our-use-of-hydrocarbons-has-changed) |
| MAT-18 | Identify the raw materials for polymers | SC5-MAT-01 | [chemistry/polymers](https://stage-5-science-help.xtattik.workers.dev/chemistry/polymers/#raw-materials-for-polymers) |
| MAT-19 | Investigate the properties of a range of polymers *(practical)* | SC5-MAT-01 | [chemistry/polymers](https://stage-5-science-help.xtattik.workers.dev/chemistry/polymers/#properties-of-common-plastics) |
| MAT-20 | Survey the local area for the amount and types of polymers *(practical)* | SC5-MAT-01 | [chemistry/polymers](https://stage-5-science-help.xtattik.workers.dev/chemistry/polymers/#surveying-plastics-in-your-area) |
| MAT-21 | Investigate the biodegradability of packaging materials *(practical)* | SC5-MAT-01 | [chemistry/polymers](https://stage-5-science-help.xtattik.workers.dev/chemistry/polymers/#biodegradability) |
| MAT-22 | Use case studies to explain bioaccumulation of microplastics | SC5-MAT-01 | [chemistry/polymers](https://stage-5-science-help.xtattik.workers.dev/chemistry/polymers/#microplastics-and-bioaccumulation) |
| MAT-23 | In context: environmental impacts of alternatives to crude-oil materials | SC5-MAT-01 | [chemistry/polymers](https://stage-5-science-help.xtattik.workers.dev/chemistry/polymers/#in-context-alternatives-to-crude-oil-plastics) |

### Environmental sustainability

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| ENV-01 | Identify the principles and goals of sustainability | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#what-is-sustainability) |
| ENV-02 | Propose valid solutions to sustainability problems | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#proposing-a-valid-solution) |
| ENV-03 | Distinguish climate and weather | SC5-ENV-01 | [earth-and-space/climate-and-greenhouse-effect](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-and-greenhouse-effect/#weather-and-climate) |
| ENV-04 | Use data to find trends in world climate | SC5-ENV-01 | [earth-and-space/climate-and-greenhouse-effect](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-and-greenhouse-effect/#what-the-data-shows) |
| ENV-05 | Explain the natural greenhouse effect | SC5-ENV-01 | [earth-and-space/climate-and-greenhouse-effect](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-and-greenhouse-effect/#the-natural-greenhouse-effect) |
| ENV-06 | ⚠ Use emissions and temperature data to explain the enhanced greenhouse effect and its impacts | SC5-ENV-01 | [earth-and-space/climate-and-greenhouse-effect](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-and-greenhouse-effect/#the-enhanced-greenhouse-effect) |
| ENV-07 | Identify pros and cons of ways to reduce greenhouse gas emissions | SC5-ENV-01 | [earth-and-space/climate-and-greenhouse-effect](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-and-greenhouse-effect/#reducing-greenhouse-gas-emissions) |
| ENV-08 | Analyse data linking industrialisation and rising global temperature | SC5-ENV-01 | [earth-and-space/climate-and-greenhouse-effect](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-and-greenhouse-effect/#industry-and-emissions) |
| ENV-09 | Identify the characteristics of climate change | SC5-ENV-01 | [earth-and-space/climate-change](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-change/#what-climate-change-looks-like) |
| ENV-10 | Investigate and report on the consequences of climate change | SC5-ENV-01 | [earth-and-space/climate-change](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-change/#investigating-a-consequence-report-structure) |
| ENV-11 | Investigate effects of climate change on the water cycle and ecosystems | SC5-ENV-01 | [earth-and-space/climate-change](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-change/#effects-on-the-water-cycle) |
| ENV-12 | Investigate how satellites collect global climate data and how it is used | SC5-ENV-01 | [earth-and-space/climate-change](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/climate-change/#satellites-watching-the-whole-planet) |
| ENV-13 | Describe causes of environmental pollution and their implications | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#pollution) |
| ENV-14 | Research Aboriginal and Torres Strait Islander sustainable harvesting practices and Cultural protocols | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#aboriginal-and-torres-strait-islander-sustainable-practices) |
| ENV-15 | Discuss alternatives to current resource use (reduce, reuse, recycle) | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#reduce-reuse-recycle) |
| ENV-16 | Describe current recycling processes | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#how-recycling-works) |
| ENV-17 | Investigate new ways scientists have developed to recycle materials | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#new-ways-to-recycle) |
| ENV-18 | In context: link human activity to one specific pollution concern | SC5-ENV-01 | [earth-and-space/sustainability](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/sustainability/#in-context-farm-fertiliser-and-algal-blooms) |

### Genetics and evolutionary change

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| GEV-01 | Identify that all organisms carry information coded in genetic material | SC5-GEV-02 | [biology/dna-and-genes](https://stage-5-science-help.xtattik.workers.dev/biology/dna-and-genes/#all-living-things-carry-genetic-information) |
| GEV-02 | Model and compare DNA, gene, chromosome and genome | SC5-GEV-02 | [biology/dna-and-genes](https://stage-5-science-help.xtattik.workers.dev/biology/dna-and-genes/#dna-genes-chromosomes-and-the-genome) |
| GEV-03 | Relate the double helix structure of DNA to its functions | SC5-GEV-02 | [biology/dna-and-genes](https://stage-5-science-help.xtattik.workers.dev/biology/dna-and-genes/#how-the-structure-matches-its-jobs) |
| GEV-04 | Compare contributions of the scientists who discovered the double helix | SC5-GEV-02 | [biology/dna-and-genes](https://stage-5-science-help.xtattik.workers.dev/biology/dna-and-genes/#who-discovered-the-double-helix) |
| GEV-05 | Outline how genetic information passes on in sexual and asexual reproduction | SC5-GEV-02 | [biology/inheritance](https://stage-5-science-help.xtattik.workers.dev/biology/inheritance/#passing-on-genes-asexual-and-sexual-reproduction) |
| GEV-06 | Identify that many genes and environmental factors shape most traits | SC5-GEV-02 | [biology/inheritance](https://stage-5-science-help.xtattik.workers.dev/biology/inheritance/#variation-genes-and-environment) |
| GEV-07 | Explain how mutations cause variation with helpful, harmful or little effect | SC5-GEV-02 | [biology/inheritance](https://stage-5-science-help.xtattik.workers.dev/biology/inheritance/#mutations-and-variation) |
| GEV-08 | ⚠ Connect genotype and phenotype using Mendelian inheritance in plants and animals | SC5-GEV-02 | [biology/inheritance](https://stage-5-science-help.xtattik.workers.dev/biology/inheritance/#genotype-and-phenotype) |
| GEV-09 | ⚠ Use pedigrees and Punnett squares to predict single-gene inheritance | SC5-GEV-02 | [biology/inheritance](https://stage-5-science-help.xtattik.workers.dev/biology/inheritance/#punnett-squares) |
| GEV-10 | Identify current and emerging genetic technologies | SC5-GEV-02 | [biology/genetic-technologies](https://stage-5-science-help.xtattik.workers.dev/biology/genetic-technologies/#what-are-the-technologies) |
| GEV-11 | Discuss uses of genetic technology in conservation, agriculture, industry and medicine | SC5-GEV-02 | [biology/genetic-technologies](https://stage-5-science-help.xtattik.workers.dev/biology/genetic-technologies/#uses-of-genetic-technology) |
| GEV-12 | Discuss genetic testing and its social, economic and ethical implications | SC5-GEV-02 | [biology/genetic-technologies](https://stage-5-science-help.xtattik.workers.dev/biology/genetic-technologies/#genetic-testing-benefits-and-concerns) |
| GEV-13 | Explain how natural selection and isolation lead to change within and between species | SC5-GEV-01 | [biology/evolution](https://stage-5-science-help.xtattik.workers.dev/biology/evolution/#natural-selection-step-by-step) |
| GEV-14 | Use evidence to show how life's complexity and diversity changed over geological time | SC5-GEV-01 | [biology/evolution](https://stage-5-science-help.xtattik.workers.dev/biology/evolution/#life-over-geological-time) |
| GEV-15 | Identify and discuss Aboriginal and/or Torres Strait Islander artworks showing changes in plants and animals, including megafauna | SC5-GEV-01 | [biology/evolution](https://stage-5-science-help.xtattik.workers.dev/biology/evolution/#megafauna-in-aboriginal-and-torres-strait-islander-art) |
| GEV-16 | Discuss how the theory of evolution was developed and refined, and why origins of species matter | SC5-GEV-01 | [biology/evolution](https://stage-5-science-help.xtattik.workers.dev/biology/evolution/#how-the-theory-was-developed) |
| GEV-17 | ⚠ In context: ethical, evidence-based written argument about a genetic technology, including the HeLa cell line | SC5-GEV-02 | [biology/genetic-technologies](https://stage-5-science-help.xtattik.workers.dev/biology/genetic-technologies/#writing-an-evidence-based-argument) |

### Reactions

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| RXN-01 | Explain the law of conservation of mass | SC5-RXN-01 | [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#the-law-of-conservation-of-mass) |
| RXN-02 | Demonstrate conservation of mass in a reaction by experiment *(practical)* | SC5-RXN-01 | [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#the-law-of-conservation-of-mass) |
| RXN-03 | Explain how mass is conserved in closed systems | SC5-RXN-01 | [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#open-and-closed-systems) |
| RXN-04 | ⚠ Use IUPAC naming to write formulas for common ionic and covalent compounds | SC5-RXN-01 | [chemistry/formulas-and-naming](https://stage-5-science-help.xtattik.workers.dev/chemistry/formulas-and-naming/#naming-ionic-compounds) |
| RXN-05 | ⚠ Predict products and write word and balanced equations with states | SC5-RXN-01 | [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#balanced-equations) |
| RXN-06 | Model reactions to show atoms rearranging and mass conserved | SC5-RXN-01 | [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#atoms-are-rearranged-not-lost) |
| RXN-07 | Carry out synthesis, decomposition, displacement and neutralisation reactions to find their features *(practical)* | SC5-RXN-01 | [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#investigating-the-four-types), [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#investigation-turning-yellow-ochre-red) |
| RXN-08 | Identify pH as a measure of acidity and compare common substances with pure water | SC5-RXN-01 | [chemistry/acids-and-bases](https://stage-5-science-help.xtattik.workers.dev/chemistry/acids-and-bases/#the-ph-scale) |
| RXN-09 | Use indicators or pH meters to track pH change in neutralisation *(practical)* | SC5-RXN-01 | [chemistry/acids-and-bases](https://stage-5-science-help.xtattik.workers.dev/chemistry/acids-and-bases/#tracking-ph-during-neutralisation) |
| RXN-10 | Explain how concentration, surface area, temperature and catalysts change reaction rate | SC5-RXN-02 | [chemistry/rates-of-reaction](https://stage-5-science-help.xtattik.workers.dev/chemistry/rates-of-reaction/#four-factors-that-change-the-rate) |
| RXN-11 | Test a hypothesis about reaction rate, graph the data and write a scientific report *(practical)* | SC5-RXN-02 | [chemistry/rates-of-reaction](https://stage-5-science-help.xtattik.workers.dev/chemistry/rates-of-reaction/#investigating-rate-a-sample-fair-test) |
| RXN-12 | Outline how the first elements formed after the Big Bang | SC5-RXN-01 | [earth-and-space/universe](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/universe/#how-the-first-elements-formed) |
| RXN-13 | Describe what makes a nucleus unstable | SC5-RXN-01 | [chemistry/nuclear-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/nuclear-reactions/#isotopes-and-unstable-nuclei) |
| RXN-14 | ⚠ Write alpha and beta decay as nuclear equations | SC5-RXN-01 | [chemistry/nuclear-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/nuclear-reactions/#nuclear-equations) |
| RXN-15 | Identify half-life as the time for half the atoms in a sample to decay | SC5-RXN-01 | [chemistry/nuclear-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/nuclear-reactions/#half-life) |
| RXN-16 | Evaluate uses of radioisotopes in medicine, industry and environmental monitoring | SC5-RXN-01 | [chemistry/nuclear-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/nuclear-reactions/#uses-of-radioisotopes) |
| RXN-17 | Describe nuclear fission and fusion | SC5-RXN-01 | [chemistry/nuclear-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/nuclear-reactions/#fission-and-fusion) |
| RXN-18 | Outline environmental impacts of nuclear reactions, from raw materials to waste | SC5-RXN-01 | [chemistry/nuclear-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/nuclear-reactions/#environmental-impacts-of-nuclear-power) |
| RXN-19 | In context: a chemical or nuclear reaction used in industry to make an important product | SC5-RXN-01 | [chemistry/chemical-reactions](https://stage-5-science-help.xtattik.workers.dev/chemistry/chemical-reactions/#in-context-making-ammonia-the-haber-process) |

### Waves and motion

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| WAM-01 | Show that mechanical waves need a medium and EM waves do not *(practical)* | SC5-WAM-01 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#mechanical-and-electromagnetic-waves), [physics/sound](https://stage-5-science-help.xtattik.workers.dev/physics/sound/#sound-needs-a-medium) |
| WAM-02 | Use the wave model to explain energy transfer without moving particles along | SC5-WAM-01 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#what-is-a-wave) |
| WAM-03 | Compare transverse and longitudinal waves using models | SC5-WAM-01 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#transverse-and-longitudinal-waves) |
| WAM-04 | Compare the regions of the electromagnetic spectrum | SC5-WAM-01 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#the-electromagnetic-spectrum) |
| WAM-05 | Investigate amplitude, frequency, speed and wavelength *(practical)* | SC5-WAM-01 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#describing-waves) |
| WAM-06 | ⚠ Use v = fλ to relate frequency, speed and wavelength | SC5-WAM-01 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#the-wave-equation) |
| WAM-07 | Use secondary data to compare uses of EM waves | SC5-WAM-01 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#the-electromagnetic-spectrum) |
| WAM-08 | Model sound as compressions and rarefactions | SC5-WAM-01 | [physics/sound](https://stage-5-science-help.xtattik.workers.dev/physics/sound/#how-sound-travels) |
| WAM-09 | Investigate how amplitude and frequency affect volume and pitch *(practical)* | SC5-WAM-01 | [physics/sound](https://stage-5-science-help.xtattik.workers.dev/physics/sound/#pitch-and-loudness) |
| WAM-10 | Investigate the Doppler effect *(practical)* | SC5-WAM-01 | [physics/sound](https://stage-5-science-help.xtattik.workers.dev/physics/sound/#the-doppler-effect) |
| WAM-11 | Describe how the ear responds to sound | SC5-WAM-01 | [physics/sound](https://stage-5-science-help.xtattik.workers.dev/physics/sound/#how-we-hear) |
| WAM-12 | Investigate how material choice affects sound in Aboriginal and/or Torres Strait Islander instruments *(practical)* | SC5-WAM-01 | [physics/sound](https://stage-5-science-help.xtattik.workers.dev/physics/sound/#sound-in-aboriginal-and-torres-strait-islander-instruments) |
| WAM-13 | Describe how sound waves are used in medical diagnosis | SC5-WAM-01 | [physics/sound](https://stage-5-science-help.xtattik.workers.dev/physics/sound/#using-sound-in-medicine-ultrasound) |
| WAM-14 | Describe how the eye responds to light | SC5-WAM-01 | [physics/light](https://stage-5-science-help.xtattik.workers.dev/physics/light/#how-the-eye-sees) |
| WAM-15 | Investigate absorption, reflection, refraction and scattering of light *(practical)* | SC5-WAM-01 | [physics/light](https://stage-5-science-help.xtattik.workers.dev/physics/light/#what-happens-when-light-hits-something) |
| WAM-16 | Investigate everyday uses of absorption, reflection and refraction | SC5-WAM-01 | [physics/light](https://stage-5-science-help.xtattik.workers.dev/physics/light/#reflection) |
| WAM-17 | Explain how the EM spectrum is used to learn about stars | SC5-WAM-01 | [earth-and-space/universe](https://stage-5-science-help.xtattik.workers.dev/earth-and-space/universe/#learning-about-stars-from-light), [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#reading-the-light-from-stars) |
| WAM-18 | Analyse distance, time, speed, displacement and velocity by experiment *(practical)* | SC5-WAM-02 | [physics/motion](https://stage-5-science-help.xtattik.workers.dev/physics/motion/#distance-and-displacement) |
| WAM-19 | Represent motion with motion diagrams *(practical)* | SC5-WAM-02 | [physics/motion](https://stage-5-science-help.xtattik.workers.dev/physics/motion/#motion-diagrams) |
| WAM-20 | Graph and analyse distance, time and speed results *(practical)* | SC5-WAM-02 | [physics/motion](https://stage-5-science-help.xtattik.workers.dev/physics/motion/#distancetime-graphs) |
| WAM-21 | Investigate the relationship between force, mass and acceleration *(practical)* | SC5-WAM-02 | [physics/forces-and-newtons-laws](https://stage-5-science-help.xtattik.workers.dev/physics/forces-and-newtons-laws/#investigating-force-mass-and-acceleration) |
| WAM-22 | Investigate applications of Newton's laws | SC5-WAM-02 | [physics/forces-and-newtons-laws](https://stage-5-science-help.xtattik.workers.dev/physics/forces-and-newtons-laws/#newtons-laws-in-real-life-car-safety) |
| WAM-23 | ⚠ Find the net force in one dimension with vectors | SC5-WAM-02 | [physics/forces-and-newtons-laws](https://stage-5-science-help.xtattik.workers.dev/physics/forces-and-newtons-laws/#net-force) |
| WAM-24 | ⚠ Use graphs and formulas (v = d/t, a = Δv/t, F = ma) to relate the motion quantities | SC5-WAM-02 | [physics/motion](https://stage-5-science-help.xtattik.workers.dev/physics/motion/#speed-and-velocity), [physics/forces-and-newtons-laws](https://stage-5-science-help.xtattik.workers.dev/physics/forces-and-newtons-laws/#newtons-second-law-f-ma) |
| WAM-25 | In context: argue how waves and motion have changed society | SC5-WAM-02 | [physics/waves](https://stage-5-science-help.xtattik.workers.dev/physics/waves/#how-waves-changed-society) |

### Data science 2

| Code | Content (our summary) | Outcome | Where on the site |
| --- | --- | --- | --- |
| DA2-01 | Discuss investigable and non-investigable questions, including resources available | SC5-DA2-01 | [skills/proposing](https://stage-5-science-help.xtattik.workers.dev/skills/proposing/#can-it-be-investigated) |
| DA2-02 | Investigate how knowledge is checked through hypothesis testing and peer review | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#how-science-checks-itself) |
| DA2-03 | Build and use criteria to judge whether online content is valid and reliable | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#judging-online-content) |
| DA2-04 | Identify a claim that can be tested by investigation | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#testing-claims) |
| DA2-05 | Explain the evidence and reasoning behind conclusions about claims | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#claim-evidence-and-reasoning) |
| DA2-06 | Write a scientific argument showing how evidence supports a claim | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#claim-evidence-and-reasoning) |
| DA2-07 | Explain the difference between science and pseudoscience with examples | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#science-or-pseudoscience) |
| DA2-08 | Identify pseudoscientific claims | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#spotting-pseudoscience-in-the-media) |
| DA2-09 | Investigate pseudoscience in popular media | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#spotting-pseudoscience-in-the-media) |
| DA2-10 | Investigate how data or its analysis can be distorted to support a viewpoint | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#how-data-can-be-distorted) |
| DA2-11 | Decide whether a claim or theory is pseudoscientific | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#science-or-pseudoscience) |
| DA2-12 | Outline the features, collection and uses of large datasets | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#big-data) |
| DA2-13 | Use a large dataset to develop and test a question *(practical)* | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#using-a-large-dataset) |
| DA2-14 | ⚠ Do a descriptive analysis of a large dataset *(practical)* | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#descriptive-statistics) |
| DA2-15 | Outline how descriptive statistics help show patterns | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#descriptive-statistics), [skills/statistics](https://stage-5-science-help.xtattik.workers.dev/skills/statistics/#say-how-spread-out-the-results-are) |
| DA2-16 | ⚠ Do a univariate and a bivariate analysis of large datasets *(practical)* | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#univariate-and-bivariate-analysis) |
| DA2-17 | Recognise the difference between causation and correlation | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#correlation-is-not-causation), [skills/statistics](https://stage-5-science-help.xtattik.workers.dev/skills/statistics/#are-two-things-related) |
| DA2-18 | Explore how large datasets and statistics validate findings | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#big-data) |
| DA2-19 | In context: use data to make and assess a decision about a familiar issue | SC5-DA2-01 | [skills/data-science](https://stage-5-science-help.xtattik.workers.dev/skills/data-science/#in-context-using-data-to-make-a-decision) |

<!-- /table -->

## Notes on placement

- **Nuclear reactions** (RXN-13 to RXN-18) sit in the Reactions focus area, so they are on a Chemistry page. The Big Bang point (RXN-12) and using the EM spectrum to study stars (WAM-17) go to Earth and Space, The Universe and stars.
- **Materials: Resources** (MAT-01 to MAT-04) is about mining and Australian resources, so it is in Earth and Space with the Environmental sustainability pages.
- **Formulas and naming** collects MAT-10 and RXN-04, which overlap.
- **Skills pages copied from Stage 4** (Planning, Performing, Processing, Presenting, Lab safety, Using equipment) already cover most Stage 5 working scientifically at a D-C level. Stage 5 adds: hypotheses (Proposing), ethics and modifying an investigation (Planning), descriptive statistics and interpolating/extrapolating (Processing), evaluating uncertainty and alternative explanations, referencing style, and evidence-based arguments (Presenting). These still need adding to the copied pages.
- "In context" points (EGY-16, DIS-17, MAT-23, ENV-18, GEV-17, RXN-19, WAM-25, DA2-17) are teaching contexts or tasks. Pages give the background knowledge and a short example; the task itself is for Canvas.
