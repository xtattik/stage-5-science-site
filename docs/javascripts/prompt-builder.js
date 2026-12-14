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
        // PLACEHOLDER: replace with one entry per real Skills page once
        // content is written from the NESA Science 7-10 (2023) Stage 5 content.
        {
          code: "skills/placeholder-topic",
          name: "Working scientifically (topics coming soon)",
          branch: "Skills",
          points: [
            "Describe the main ideas covered in Stage 5 Working scientifically so far.",
            "Explain one idea from Stage 5 Working scientifically using an everyday example."
          ]
        },
        // ---------- Biology ----------
        // PLACEHOLDER: replace with one entry per real Biology page once
        // content is written from the NESA Science 7-10 (2023) Stage 5 content.
        {
          code: "biology/placeholder-topic",
          name: "Biology (topics coming soon)",
          branch: "Biology",
          points: [
            "Describe the main ideas covered in Stage 5 Biology so far.",
            "Explain one idea from Stage 5 Biology using an everyday example."
          ]
        },
        // ---------- Chemistry ----------
        // PLACEHOLDER: replace with one entry per real Chemistry page once
        // content is written from the NESA Science 7-10 (2023) Stage 5 content.
        {
          code: "chemistry/placeholder-topic",
          name: "Chemistry (topics coming soon)",
          branch: "Chemistry",
          points: [
            "Describe the main ideas covered in Stage 5 Chemistry so far.",
            "Explain one idea from Stage 5 Chemistry using an everyday example."
          ]
        },
        // ---------- Physics ----------
        // PLACEHOLDER: replace with one entry per real Physics page once
        // content is written from the NESA Science 7-10 (2023) Stage 5 content.
        {
          code: "physics/placeholder-topic",
          name: "Physics (topics coming soon)",
          branch: "Physics",
          points: [
            "Describe the main ideas covered in Stage 5 Physics so far.",
            "Explain one idea from Stage 5 Physics using an everyday example."
          ]
        },
        // ---------- Earth and Space ----------
        // PLACEHOLDER: replace with one entry per real Earth and Space page once
        // content is written from the NESA Science 7-10 (2023) Stage 5 content.
        {
          code: "earth-and-space/placeholder-topic",
          name: "Earth and Space (topics coming soon)",
          branch: "Earth and Space",
          points: [
            "Describe the main ideas covered in Stage 5 Earth and Space so far.",
            "Explain one idea from Stage 5 Earth and Space using an everyday example."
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
