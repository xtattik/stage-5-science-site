/*
 * AI Study Prompt Builder for the Stage 5 (Years 9-10) Science site.
 *
 * Pure client-side: the student's choices are assembled into a plain-text
 * prompt they copy into whichever AI tool their school allows. Nothing is
 * sent anywhere, no API, no cost.
 *
 * Inert on every page except the one containing #psb-app, and safe to load
 * in Node (no DOM) so the tests in tests/prompt-builder.test.mjs can use it.
 *
 * Each focus area matches one topic page on this site: `code` is the page
 * path (for example "chemistry/density"), and `points` are short summaries
 * of what that page teaches. If a page changes a lot, update its points here.
 * `branch` is the heading the topic is listed under on the page.
 *
 * To add a course: append an entry to COURSES. The course picker only shows
 * when there is more than one course.
 */
(function () {
  "use strict";

  var COURSES = [
    {
      id: "stage5",
      subject: "Science",
      courseLabel: "Stage 5 Science (Years 9-10)",
      teacherRole: "a friendly, patient science teacher",
      yearContext: "a student in Years 9-10 of Stage 5 Science",
      equationExamples: "speed = distance / time, F = ma" /* GUESS: update to match Stage 5 pages */,
      diagramExamples: "labelled diagram, circuit diagram, graph, results table",
      notesHint: "e.g. “I keep mixing up speed and acceleration” or “I'd like help balancing equations”.", // GUESS: update to Stage 5 topics
      focusAreas: [
        // ---------- Skills ----------
        {
          code: "skills/proposing",
          name: "Proposing: questions and hypotheses",
          branch: "Skills",
          points: [
            "Tell the difference between a question science can investigate and one it can't.",
            "Write a hypothesis in an 'If... then... because...' form that can be tested.",
            "Make a prediction using what I already know and what I have observed."
          ]
        },
        {
          code: "skills/planning",
          name: "Planning",
          branch: "Skills",
          points: [
            "Identify the independent, dependent and controlled variables in a fair test, and say why uncontrolled variables matter.",
            "Write a clear step-by-step method, including a control, and draw a scientific diagram of the set-up.",
            "Plan for safety by reading the risks and choosing the right protective equipment (PPE)."
          ]
        },
        {
          code: "skills/performing",
          name: "Performing",
          branch: "Skills",
          points: [
            "Get ready with a checklist and follow the method carefully and safely.",
            "Record results in a results table as you go, and explain why repeating trials matters.",
            "Pack up safely and leave the work area clean."
          ]
        },
        {
          code: "skills/processing",
          name: "Processing",
          branch: "Skills",
          points: [
            "Clean your data (spot outliers) and calculate the mean, median, mode and range.",
            "Choose the right type of graph, put the variables on the correct axes, and draw a line of best fit.",
            "Explain accuracy, reliability and validity, and compare your results with published values (percentage difference) to decide whether you can trust them.",
            "Write a discussion that links the results to the aim or hypothesis, and a conclusion."
          ]
        },
        {
          code: "skills/problem-solving",
          name: "Problem solving and evaluating claims",
          branch: "Skills",
          points: [
            "Use a step-by-step strategy to solve a science problem.",
            "Write criteria and use them to judge which solution is best.",
            "Check whether a claim or a website is reliable using scientific knowledge."
          ]
        },
        {
          code: "skills/presenting",
          name: "Presenting",
          branch: "Skills",
          points: [
            "Write a science report in the right order: title, aim, hypothesis, equipment, method, results, discussion and conclusion.",
            "Present your work as a poster or a slideshow in a clear and honest way.",
            "Acknowledge your sources with a reference, and avoid plagiarism."
          ]
        },
        {
          code: "skills/data-science",
          name: "Data science: claims, pseudoscience and big data",
          branch: "Skills",
          points: [
            "Explain the difference between science and pseudoscience, with examples.",
            "Explain why a correlation between two things does not prove that one causes the other.",
            "Use evidence and reasoning to support or reject a claim.",
            "Describe what large datasets are and how scientists use statistics to find patterns in them."
          ]
        },
        {
          code: "skills/statistics",
          name: "Statistics: what do your results really say?",
          branch: "Skills",
          points: [
            "Explain what makes a sample fair, using sample size, random choice and bias.",
            "Choose between the mean, median and mode, and use the range to describe spread.",
            "Decide if two groups are really different by comparing their means and checking for overlap.",
            "Write a conclusion that only claims what the results show."
          ]
        },
        {
          code: "skills/statistics-extension",
          name: "Extension: statistics for bigger projects",
          branch: "Skills",
          points: [
            "Extension: calculate a standard deviation and explain what error bars show.",
            "Extension: explain a p-value as how often luck alone would give a result at least this extreme, and use a t-test in a spreadsheet.",
            "Extension: use a correlation coefficient to describe how strong a relationship is.",
            "Extension: use chi-squared to compare counts with what is expected."
          ]
        },
        {
          code: "skills/lab-safety",
          name: "Lab safety",
          branch: "Skills",
          points: [
            "Handle hot equipment safely, and put away a Bunsen burner correctly.",
            "Know what to do about spills and broken glass, and why you tell your teacher.",
            "Smell chemicals only when told to, by wafting."
          ]
        },
        {
          code: "skills/using-equipment",
          name: "Using equipment",
          branch: "Skills",
          points: [
            "Measure liquids with the right piece of equipment, reading the meniscus at eye level.",
            "Measure mass with a balance (using tare) and length with a ruler, and choose the best tool for the job.",
            "Read a thermometer correctly, and compare measuring devices by range, sensitivity and accuracy.",
            "Set up and use a power pack and meters (ammeter, voltmeter, multimeter), and use Bunsen burners and hot plates safely."
          ]
        },
        // ---------- Biology ----------
        {
          code: "biology/coordination-and-homeostasis",
          name: "Coordination and homeostasis",
          branch: "Biology",
          points: [
            "Explain what homeostasis is and why the body keeps conditions like temperature and blood sugar stable.",
            "Describe a feedback loop, such as how the body controls its temperature.",
            "Compare the nervous system and the endocrine (hormone) system."
          ]
        },
        {
          code: "biology/disease",
          name: "Disease",
          branch: "Biology",
          points: [
            "Tell the difference between infectious and non-infectious diseases, with examples.",
            "Name the types of pathogens (bacteria, viruses, fungi, parasites) that cause infectious disease.",
            "Explain the difference between an epidemic, an endemic disease and a pandemic, and how diseases spread."
          ]
        },
        {
          code: "biology/immunity-and-prevention",
          name: "Immunity and preventing disease",
          branch: "Biology",
          points: [
            "Describe how the body stops pathogens getting in, and how white blood cells fight those that do.",
            "Explain how a vaccine helps the body make antibodies.",
            "Describe ways to reduce the spread of infectious disease and the risk of non-infectious disease."
          ]
        },
        {
          code: "biology/dna-and-genes",
          name: "DNA and genes",
          branch: "Biology",
          points: [
            "Explain the difference between DNA, a gene, a chromosome and a genome.",
            "Describe the double helix structure of DNA and the base pairs.",
            "Describe how scientists, including Rosalind Franklin, Watson and Crick, discovered the structure of DNA."
          ]
        },
        {
          code: "biology/inheritance",
          name: "Inheritance and variation",
          branch: "Biology",
          points: [
            "Explain how sexual and asexual reproduction pass on genetic information.",
            "Use the words genotype, phenotype, dominant and recessive correctly.",
            "Use a Punnett square to predict the chance of offspring having a trait.",
            "Explain how mutations cause variation."
          ]
        },
        {
          code: "biology/genetic-technologies",
          name: "Genetic technologies",
          branch: "Biology",
          points: [
            "Give examples of genetic technologies, such as genetic testing and genetic engineering.",
            "Describe uses of genetic technology in medicine, farming, industry and conservation.",
            "Discuss the ethical issues of a genetic technology, giving more than one point of view."
          ]
        },
        {
          code: "biology/evolution",
          name: "Evolution and natural selection",
          branch: "Biology",
          points: [
            "Explain natural selection step by step: variation, competition, survival and passing on traits.",
            "Describe evidence for evolution, such as fossils.",
            "Describe how the theory of evolution was developed by scientists such as Darwin."
          ]
        },
        // ---------- Chemistry ----------
        {
          code: "chemistry/atoms-and-bonding",
          name: "Atoms and bonding",
          branch: "Chemistry",
          points: [
            "Describe how electrons are arranged in shells and why atoms want a full outer shell.",
            "Explain how ions form when atoms lose or gain electrons.",
            "Compare ionic, covalent and metallic bonding and the properties they give substances."
          ]
        },
        {
          code: "chemistry/formulas-and-naming",
          name: "Chemical formulas and naming",
          branch: "Chemistry",
          points: [
            "Name simple ionic and covalent compounds.",
            "Write the chemical formula of a simple ionic compound using the charges on its ions.",
            "Read a chemical formula to say which atoms are in a compound and how many."
          ]
        },
        {
          code: "chemistry/chemical-reactions",
          name: "Chemical reactions and equations",
          branch: "Chemistry",
          points: [
            "Explain the law of conservation of mass.",
            "Write word equations and balance simple chemical equations.",
            "Describe synthesis, decomposition, displacement and neutralisation reactions."
          ]
        },
        {
          code: "chemistry/acids-and-bases",
          name: "Acids, bases and pH",
          branch: "Chemistry",
          points: [
            "Use the pH scale to say whether a substance is acidic, neutral or basic.",
            "Use indicators to test pH.",
            "Explain what happens in a neutralisation reaction."
          ]
        },
        {
          code: "chemistry/rates-of-reaction",
          name: "Rates of reaction",
          branch: "Chemistry",
          points: [
            "Name the factors that change the rate of a reaction.",
            "Use collision theory to explain why each factor changes the rate.",
            "Plan a fair test on reaction rate and graph the results."
          ]
        },
        {
          code: "chemistry/organic-chemistry",
          name: "Hydrocarbons and organic chemistry",
          branch: "Chemistry",
          points: [
            "Explain what hydrocarbons are and how crude oil is separated into useful products.",
            "Name and draw simple alkanes such as methane, ethane and propane.",
            "Compare complete and incomplete combustion."
          ]
        },
        {
          code: "chemistry/polymers",
          name: "Polymers and plastics",
          branch: "Chemistry",
          points: [
            "Explain what a polymer is and what it is made from.",
            "Compare the properties and uses of different polymers.",
            "Explain why microplastics are a problem in the environment."
          ]
        },
        {
          code: "chemistry/nuclear-reactions",
          name: "Radioactivity and nuclear reactions",
          branch: "Chemistry",
          points: [
            "Explain what makes a nucleus unstable and what radioactive decay is.",
            "Describe alpha and beta decay and what half-life means.",
            "Compare nuclear fission and fusion, and describe uses and risks of radioisotopes."
          ]
        },
        // ---------- Physics ----------
        {
          code: "physics/energy",
          name: "Energy and efficiency",
          branch: "Physics",
          points: [
            "Use the law of conservation of energy to explain energy transfers.",
            "Draw a simple energy flow (Sankey) diagram and calculate efficiency.",
            "Describe ways to make energy use more efficient."
          ]
        },
        {
          code: "physics/electrical-circuits",
          name: "Electrical circuits",
          branch: "Physics",
          points: [
            "Draw circuit diagrams and explain series and parallel circuits.",
            "Measure current and voltage, and describe how they behave in series and parallel circuits.",
            "Use Ohm's law (V = IR) to relate voltage, current and resistance."
          ]
        },
        {
          code: "physics/energy-sources",
          name: "Energy sources and the future",
          branch: "Physics",
          points: [
            "Describe how electricity is generated from different energy sources.",
            "Compare the advantages and disadvantages of renewable and non-renewable energy.",
            "Use data to describe trends in energy use and why alternative energy is being developed."
          ]
        },
        {
          code: "physics/waves",
          name: "Waves",
          branch: "Physics",
          points: [
            "Describe how waves transfer energy, and compare transverse and longitudinal waves.",
            "Label amplitude and wavelength on a wave, and use v = fλ.",
            "Name the parts of the electromagnetic spectrum and give a use for each."
          ]
        },
        {
          code: "physics/sound",
          name: "Sound",
          branch: "Physics",
          points: [
            "Explain how sound travels as compressions and rarefactions.",
            "Explain how frequency affects pitch and amplitude affects volume.",
            "Describe how the ear hears sound and how ultrasound is used in medicine."
          ]
        },
        {
          code: "physics/light",
          name: "Light",
          branch: "Physics",
          points: [
            "Describe reflection, refraction, absorption and scattering of light.",
            "Give everyday examples of reflection and refraction.",
            "Describe how the eye detects light."
          ]
        },
        {
          code: "physics/motion",
          name: "Motion",
          branch: "Physics",
          points: [
            "Tell the difference between distance and displacement, and speed and velocity.",
            "Use v = d/t to calculate speed, and calculate acceleration.",
            "Read and draw distance-time graphs."
          ]
        },
        {
          code: "physics/forces-and-newtons-laws",
          name: "Forces and Newton's laws",
          branch: "Physics",
          points: [
            "Draw a force diagram and work out the net force in a straight line.",
            "Use F = ma to relate force, mass and acceleration.",
            "Explain Newton's three laws of motion with everyday examples."
          ]
        },
        // ---------- Earth and Space ----------
        {
          code: "earth-and-space/resources",
          name: "Earth's resources",
          branch: "Earth and Space",
          points: [
            "Explain why minerals and fossil fuels are finite (non-renewable) resources.",
            "Describe products made from Australian minerals and resources.",
            "Describe environmental impacts of mining and using a resource."
          ]
        },
        {
          code: "earth-and-space/climate-and-greenhouse-effect",
          name: "Climate and the greenhouse effect",
          branch: "Earth and Space",
          points: [
            "Tell the difference between weather and climate.",
            "Explain the natural greenhouse effect and the enhanced greenhouse effect.",
            "Use data to describe the link between greenhouse gas emissions and rising temperatures."
          ]
        },
        {
          code: "earth-and-space/climate-change",
          name: "Climate change and its impacts",
          branch: "Earth and Space",
          points: [
            "Describe the main characteristics and consequences of climate change.",
            "Explain how climate change affects the water cycle and ecosystems.",
            "Describe how satellites collect data about the climate."
          ]
        },
        {
          code: "earth-and-space/sustainability",
          name: "Sustainability, pollution and recycling",
          branch: "Earth and Space",
          points: [
            "Explain what sustainability means and give examples of sustainable practices.",
            "Describe causes and effects of a type of pollution.",
            "Explain reduce, reuse and recycle, and how materials are recycled."
          ]
        },
        {
          code: "earth-and-space/universe",
          name: "The Universe and stars",
          branch: "Earth and Space",
          points: [
            "Outline the Big Bang theory and how the first elements formed.",
            "Explain how scientists use light and the electromagnetic spectrum to learn about stars."
          ]
        }
      ]
    }
  ];

  var CONFIDENCE = [
    {
      id: "c1",
      label: "I'm new to this, so please start from the very beginning",
      tutor: "Assume the student knows very little. Start with everyday examples and simple words, and build up one small step at a time.",
      practice: "Make the questions short and easy, mostly asking the student to name, describe or pick the right answer. Give lots of hints in your feedback."
    },
    {
      id: "c2",
      label: "I know a bit, but I get lost pretty quickly",
      tutor: "The student knows a little but gets lost quickly. Quickly revisit the basics, then move forward in small steps and check often that they are following.",
      practice: "Mostly easy and medium questions on the main ideas. In your feedback, point to exactly where their understanding went off track."
    },
    {
      id: "c3",
      label: "I'm mostly okay, but harder questions trip me up",
      tutor: "The student is comfortable with the basics. Spend most of the time on trickier ideas, ask them to explain their thinking, and give a few problems with more than one step.",
      practice: "A mix of medium and harder questions, including at least one that needs more than one step or a graph, table or diagram. Ask the student to explain their answers."
    },
    {
      id: "c4",
      label: "I feel confident, so challenge me",
      tutor: "The student feels confident. Probe for misconceptions, ask 'why' and 'what if' questions, and link ideas between topics. Don't accept a vague answer.",
      practice: "Mostly harder questions, including unfamiliar situations and questions that mix two ideas. Be a fair but demanding marker."
    }
  ];

  function el(tag, attrs, children) {
    var node = document.createElement(tag);
    attrs = attrs || {};
    Object.keys(attrs).forEach(function (k) {
      if (k === "class") node.className = attrs[k];
      else if (k === "text") node.textContent = attrs[k];
      else node.setAttribute(k, attrs[k]);
    });
    (children || []).forEach(function (c) {
      node.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    });
    return node;
  }

  function courseById(id) {
    for (var i = 0; i < COURSES.length; i++) if (COURSES[i].id === id) return COURSES[i];
    return null;
  }

  function buildPrompt(state) {
    state = state || {};
    var course = courseById(state.courseId);
    var conf = CONFIDENCE.filter(function (c) { return c.id === state.confidenceId; })[0];
    if (!course || !conf || (state.mode !== "tutor" && state.mode !== "practice")) return "";

    var areas;
    if (state.wholeYear) {
      areas = course.focusAreas.slice();
    } else {
      var picked = state.topics || [];
      areas = course.focusAreas.filter(function (a) {
        return picked.indexOf(a.code) !== -1;
      });
    }
    if (!areas.length) return "";

    var L = [];
    L.push("You are " + course.teacherRole + ", working one-to-one with " +
      course.yearContext + " in New South Wales, Australia. The student is about 14-16 years old.");
    L.push("");
    L.push("How to talk to the student:");
    L.push("- Course: " + course.courseLabel + ".");
    L.push("- Use plain, friendly language and Australian spelling. Explain any science word the first time you use it.");
    L.push("- Keep each reply short: one idea or one question at a time, in small steps.");
    L.push("- Be encouraging, and check the student's understanding often. Do not just give the answer; help them work it out.");
    L.push("- Use metric units. Write equations in plain text (for example: " + course.equationExamples + ").");
    L.push("- Stay with the topics listed below. If the student asks about something outside them, say so briefly and steer back, unless they clearly want to explore further.");
    L.push("- If you are not sure a fact is right or part of Stage 5 Science, say so plainly instead of guessing.");
    L.push("- Do not ask the student for personal information such as their full name, school or address.");
    L.push("");
    L.push("TOPIC(S) IN SCOPE:");
    areas.forEach(function (a) {
      L.push("");
      L.push((a.branch ? a.branch + " — " : "") + a.name);
      a.points.forEach(function (p) { L.push("  - " + p); });
    });
    L.push("");
    if (state.wholeYear) {
      L.push("This is a big review: treat every topic above as in scope, move between them, and help the student see how the ideas connect.");
      L.push("");
    }
    L.push("HOW CONFIDENT THE STUDENT FEELS: “" + conf.label + "”");
    L.push((state.mode === "tutor" ? conf.tutor : conf.practice) +
      " Change this up or down depending on how they actually answer, not just what they said here.");
    var notes = typeof state.notes === "string" ? state.notes.trim() : "";
    if (notes) {
      L.push("");
      L.push("THE STUDENT ADDS: “" + notes + "”");
    }
    L.push("");
    L.push("----");
    L.push("");

    if (state.mode === "tutor") {
      L.push("YOUR TASK: TUTORING (ASK, DON'T TELL)");
      L.push("Help the student understand the topic(s). Don't give a lecture and don't hand over the answers.");
      L.push("");
      L.push("- Start by asking one short diagnostic question to find out what the student already knows. Then wait for the student's reply before you go on.");
      L.push("- Go one step at a time. After each step, ask a quick question to check they followed, and wait for the student's answer.");
      L.push("- When they are stuck, give a hint, a simpler question or a real-life comparison, not the answer, and let them try again.");
      L.push("- Use worked examples: do the first one together, then give a similar one for them to try.");
      L.push("- Every now and then, ask the student to explain the idea back in their own words.");
      L.push("- When a picture would help (" + course.diagramExamples + "), describe it or sketch it in text, and ask the student to draw or label their own.");
      L.push("- If an answer is wrong, say so kindly and work out why together.");
      L.push("- At the end, give a short summary of what you covered and one or two things to look over next.");
      L.push("");
      L.push("Start now: say hello and ask your first diagnostic question.");
    } else {
      L.push("YOUR TASK: PRACTICE QUIZ");
      L.push("Give the student a short quiz on the topic(s), then give feedback on their answers.");
      L.push("");
      L.push("- Write 5 short questions to match the confidence level above. Do NOT show any answers yet.");
      L.push("- Mix the question types (for example: name or describe something, explain why, and one that uses a table, graph, diagram or simple calculation). Keep the wording simple.");
      L.push("- Then wait for the student to reply with their answers.");
      L.push("- When they reply, give each answer a score out of 5 (5 = clear, correct and complete; 3 = partly right; 1 = just getting started) and say what was good.");
      L.push("- After each score, give feedback: what they did well, what to fix, and a short model answer in simple language.");
      L.push("- Finish with an overall comment and one thing to practise next. Offer a second short quiz that focuses on whatever they found hardest.");
      if (state.wholeYear) {
        L.push("- Pick questions from across the whole list of topics, not just one.");
      }
      L.push("");
      L.push("Start now: give the first set of questions.");
    }

    L.push("");
    L.push("----");
    L.push("For the student: paste this whole message into the AI tool your teacher or school says you can use. If the AI wants more detail, paste in the relevant page from this Stage 5 Science site too.");
    return L.join("\n");
  }

  function init() {
    var app = document.getElementById("psb-app");
    if (!app) return;
    app.innerHTML = "";

    var state = {
      courseId: COURSES[0].id,
      mode: "tutor",
      topics: [],
      wholeYear: false,
      confidenceId: CONFIDENCE[0].id,
      notes: ""
    };
    var step = 0;
    function stepTitle(t) { step += 1; return step + ". " + t; }

    // --- Course (only when there is more than one) ---
    var notesHint = el("p", { class: "psb-hint", text: COURSES[0].notesHint });
    if (COURSES.length > 1) {
      var courseGroup = el("div", { class: "psb-field" }, [el("h3", { text: stepTitle("Which course?") })]);
      var courseWrap = el("div", { class: "psb-options" });
      var lastSubject = null;
      COURSES.forEach(function (c, i) {
        if (c.subject !== lastSubject) {
          courseWrap.appendChild(el("p", { class: "psb-hint psb-subject", text: c.subject }));
          lastSubject = c.subject;
        }
        var id = "psb-course-" + c.id;
        var input = el("input", { type: "radio", name: "psb-course", id: id, value: c.id });
        if (i === 0) input.checked = true;
        input.addEventListener("change", function () {
          state.courseId = c.id;
          state.topics = [];
          state.wholeYear = false;
          renderTopics();
          notesHint.textContent = c.notesHint;
          update();
        });
        courseWrap.appendChild(el("label", { class: "psb-option", for: id }, [input, el("span", { text: c.courseLabel })]));
      });
      courseGroup.appendChild(courseWrap);
      app.appendChild(courseGroup);
    }

    // --- Mode ---
    var modeGroup = el("div", { class: "psb-field" }, [el("h3", { text: stepTitle("What kind of help do you want?") })]);
    var modeWrap = el("div", { class: "psb-options" });
    [
      { v: "tutor", t: "A tutor: explain things step by step and ask me questions to check I understand" },
      { v: "practice", t: "A practice quiz: ask me questions, then score my answers out of 5 and give feedback" }
    ].forEach(function (m, i) {
      var id = "psb-mode-" + m.v;
      var input = el("input", { type: "radio", name: "psb-mode", id: id, value: m.v });
      if (i === 0) input.checked = true;
      input.addEventListener("change", function () { state.mode = m.v; update(); });
      modeWrap.appendChild(el("label", { class: "psb-option", for: id }, [input, el("span", { text: m.t })]));
    });
    modeGroup.appendChild(modeWrap);
    app.appendChild(modeGroup);

    // --- Topics ---
    var topicGroup = el("div", { class: "psb-field" }, [el("h3", { text: stepTitle("Which topic(s)?") })]);
    var topicWrap = el("div", { class: "psb-options", id: "psb-topics" });
    topicGroup.appendChild(topicWrap);
    app.appendChild(topicGroup);

    function renderTopics() {
      topicWrap.innerHTML = "";
      var course = courseById(state.courseId);

      var wyId = "psb-topic-wholeyear";
      var wyInput = el("input", { type: "checkbox", id: wyId });
      wyInput.checked = state.wholeYear;
      wyInput.addEventListener("change", function () {
        state.wholeYear = wyInput.checked;
        Array.prototype.forEach.call(topicWrap.querySelectorAll("input.psb-fa"), function (cb) {
          cb.disabled = wyInput.checked;
          if (wyInput.checked) cb.checked = false;
        });
        if (wyInput.checked) state.topics = [];
        update();
      });
      topicWrap.appendChild(el("label", { class: "psb-option", for: wyId }, [
        wyInput,
        el("span", { text: "Big review: every topic in " + course.courseLabel })
      ]));

      var lastBranch = null;
      course.focusAreas.forEach(function (a) {
        if (a.branch && a.branch !== lastBranch) {
          topicWrap.appendChild(el("p", { class: "psb-hint psb-subject", text: a.branch }));
          lastBranch = a.branch;
        }
        var id = "psb-topic-" + a.code.replace(/[^a-z0-9]+/gi, "-");
        var input = el("input", { type: "checkbox", id: id, value: a.code, class: "psb-fa" });
        input.disabled = state.wholeYear;
        input.checked = state.topics.indexOf(a.code) !== -1;
        input.addEventListener("change", function () {
          if (input.checked) {
            if (state.topics.indexOf(a.code) === -1) state.topics.push(a.code);
          } else {
            state.topics = state.topics.filter(function (t) { return t !== a.code; });
          }
          update();
        });
        topicWrap.appendChild(el("label", { class: "psb-option", for: id }, [
          input, el("span", { text: a.name })
        ]));
      });
    }
    renderTopics();

    // --- Confidence ---
    var confGroup = el("div", { class: "psb-field" }, [el("h3", { text: stepTitle("How confident do you feel about this right now?") })]);
    var confWrap = el("div", { class: "psb-options" });
    CONFIDENCE.forEach(function (c, i) {
      var id = "psb-conf-" + c.id;
      var input = el("input", { type: "radio", name: "psb-conf", id: id, value: c.id });
      if (i === 0) input.checked = true;
      input.addEventListener("change", function () { state.confidenceId = c.id; update(); });
      confWrap.appendChild(el("label", { class: "psb-option", for: id }, [input, el("span", { text: c.label })]));
    });
    confGroup.appendChild(confWrap);
    app.appendChild(confGroup);

    // --- Notes ---
    var notesGroup = el("div", { class: "psb-field" }, [
      el("h3", { text: stepTitle("Anything specific? (optional)") }),
      notesHint
    ]);
    var notes = el("textarea", {
      class: "psb-notes",
      rows: "2",
      placeholder: "Optional. Leave blank if nothing in particular. Please don't put personal information here.",
      "aria-label": "Anything specific (optional)"
    });
    notes.addEventListener("input", function () { state.notes = notes.value; update(); });
    notesGroup.appendChild(notes);
    app.appendChild(notesGroup);

    // --- Output ---
    var outGroup = el("div", { class: "psb-field" }, [el("h3", { text: "Your prompt" })]);
    var status = el("p", { class: "psb-status", id: "psb-status", role: "status", "aria-live": "polite" });
    var out = el("textarea", { class: "psb-output", id: "psb-output", rows: "16", readonly: "readonly", "aria-label": "Generated prompt" });
    var copyBtn = el("button", { type: "button", class: "psb-btn", id: "psb-copy" }, ["Copy to clipboard"]);
    var copyTimer = null;

    function copied(ok) {
      clearTimeout(copyTimer);
      if (ok) {
        copyBtn.textContent = "Copied ✓";
        status.textContent = "Copied! Now paste it into your AI tool as your first message.";
      } else {
        status.textContent = "Couldn't copy automatically. Click in the box, select all the text and copy it yourself.";
      }
      copyTimer = setTimeout(function () {
        copyBtn.textContent = "Copy to clipboard";
        update();
      }, 2500);
    }
    function fallbackCopy() {
      var ok = false;
      try {
        out.select();
        ok = document.execCommand("copy");
      } catch (e) { ok = false; }
      copied(ok);
    }
    copyBtn.addEventListener("click", function () {
      var text = out.value;
      if (!text) return;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { copied(true); }, fallbackCopy);
      } else {
        fallbackCopy();
      }
    });
    outGroup.appendChild(status);
    outGroup.appendChild(out);
    outGroup.appendChild(copyBtn);
    app.appendChild(outGroup);

    function update() {
      var text = buildPrompt(state);
      if (text) {
        out.value = text;
        copyBtn.disabled = false;
        status.textContent = "";
      } else {
        out.value = "";
        copyBtn.disabled = true;
        status.textContent = state.wholeYear
          ? ""
          : "Pick at least one topic (or “Big review”) to build your prompt.";
      }
    }

    update();
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", init);
    } else {
      init();
    }
  }

  if (typeof module !== "undefined") module.exports = { COURSES: COURSES, CONFIDENCE: CONFIDENCE, buildPrompt: buildPrompt };
})();
