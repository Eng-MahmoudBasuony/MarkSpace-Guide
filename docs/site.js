/* Shared, dependency-free controls for the bilingual guide. */
(() => {
  "use strict";
  const language = document.documentElement.lang;
  const byId = (id) => document.getElementById(id);
  const guideDialog = byId("guide-dialog");
  const imageDialog = byId("image-dialog");
  let content;
  let slideIndex = 0;
  let activeGuide;
  let activeTopic;
  let stepIndex = 0;
  let returnFocus;

  const formatNumber = (value) => new Intl.NumberFormat(language).format(value);
  const setText = (id, value) => {
    byId(id).textContent = value;
  };
  function setBodyLock() {
    document.body.classList.toggle(
      "modal-open",
      guideDialog.open || imageDialog.open,
    );
  }
  function showFallback(id) {
    const details = byId(`guide-${id}`);
    if (!details) return;
    details.open = true;
    details.scrollIntoView({ block: "start" });
  }
  function updateSlide(index, focusTab = false) {
    const slides = content.slides;
    slideIndex = (index + slides.length) % slides.length;
    const slide = slides[slideIndex];
    const image = byId("slide-image");
    image.src = slide.image;
    image.alt = slide.title;
    image.parentElement.className = `showcase-screen ${slide.position}`;
    setText("slide-title", slide.title);
    setText("slide-text", slide.text);
    const choices = byId("slide-choices");
    choices.hidden = !slide.choices?.length;
    choices.replaceChildren(
      ...(slide.choices || []).map((choice) => {
        const article = document.createElement("article");
        const title = document.createElement("h3");
        title.textContent = choice.title;
        const description = document.createElement("p");
        description.textContent = choice.text;
        const action = document.createElement("a");
        action.href = `#guide-item-types`;
        action.dataset.guide = "item-types";
        action.dataset.step = String(choice.step);
        action.textContent = choice.action;
        article.append(title, description, action);
        return article;
      }),
    );
    const link = byId("slide-guide");
    link.dataset.guide = slide.guide;
    link.href = `#guide-${slide.guide}`;
    document.querySelector(".slide-count").textContent =
      `${String(slideIndex + 1).padStart(2, "0")} / ${String(slides.length).padStart(2, "0")}`;
    document.querySelectorAll("[data-slide]").forEach((tab, i) => {
      tab.setAttribute("aria-selected", String(i === slideIndex));
      tab.tabIndex = i === slideIndex ? 0 : -1;
    });
    byId("slide-panel").setAttribute(
      "aria-labelledby",
      `slide-tab-${slideIndex}`,
    );
    if (focusTab) byId(`slide-tab-${slideIndex}`).focus();
  }
  function renderStep() {
    const step = activeTopic.steps[stepIndex];
    setText("topic-title", activeTopic.title);
    const last = stepIndex === activeTopic.steps.length - 1;
    const ui = content.ui;
    setText("guide-breadcrumb", `${ui.how} / ${activeGuide.title}`);
    setText("guide-title", activeGuide.title);
    setText("guide-intro", activeGuide.intro);
    setText(
      "step-count",
      `${formatNumber(stepIndex + 1)} ${ui.of} ${formatNumber(activeTopic.steps.length)}`,
    );
    setText("step-title", step.title);
    setText("step-text", step.text);
    setText(
      "step-image-note",
      activeGuide.id === "sync" ? ui.syncScreenshot : ui.screenshotNote,
    );
    setText("guide-extra", activeGuide.extra);
    byId("guide-extra").hidden = !last;
    byId("provider-notes").hidden = activeGuide.id !== "backgrounds" || !last;
    const image = byId("step-image");
    // Show the relevant region at a readable size; enlargement keeps the full screenshot.
    const cropHeight = 62.5;
    const centerY = step.focus ? step.focus[1] + step.focus[3] / 2 : 50;
    const cropTop = Math.min(
      100 - cropHeight,
      Math.max(0, centerY - cropHeight / 2),
    );
    image.style.top = `${(-cropTop / cropHeight) * 100}%`;
    image.src = step.image;
    image.alt = `${step.title}. ${step.text}`;
    const focus = byId("focus-box");
    focus.hidden = !step.focus;
    if (step.focus) {
      const [x, y, width, height] = step.focus;
      Object.assign(focus.style, {
        left: `${Math.max(0, x - 0.4)}%`,
        top: `${Math.max(0, ((y - cropTop - 0.6) / cropHeight) * 100)}%`,
        width: `${Math.min(100 - x, width + 0.8)}%`,
        height: `${(Math.min(100 - y, height + 1.2) / cropHeight) * 100}%`,
      });
      setText("focus-number", formatNumber(stepIndex + 1));
    }
    const callout = byId("focus-callout");
    callout.hidden = !step.focus || step.focus[2] > 25 || step.focus[3] > 20;
    if (!callout.hidden) {
      const [x, y, width, height] = step.focus;
      callout.textContent = step.title;
      Object.assign(callout.style, {
        left: `${Math.min(65, Math.max(3, x))}%`,
        top: `${Math.min(78, ((y - cropTop + height + 5) / cropHeight) * 100)}%`,
      });
    }
    const progress = byId("step-progress");
    progress.replaceChildren(
      ...activeTopic.steps.map((item, i) => {
        const button = document.createElement("button");
        button.type = "button";
        button.setAttribute(
          "aria-label",
          `${ui.step} ${formatNumber(i + 1)}: ${item.title}`,
        );
        if (i === stepIndex) button.setAttribute("aria-current", "step");
        if (i < stepIndex) button.className = "completed";
        button.addEventListener("click", () => goToStep(i));
        return button;
      }),
    );
    byId("previous-step").disabled = stepIndex === 0;
    setText(
      "next-step",
      last ? ui.topicDone : `${ui.next} ${language === "ar" ? "←" : "→"}`,
    );
    setText("next-hint", last ? "" : activeTopic.steps[stepIndex + 1].title);
  }
  function goToStep(index) {
    stepIndex = Math.max(0, Math.min(index, activeTopic.steps.length - 1));
    renderStep();
    document.querySelector(".guide-scroll").scrollTop = 0;
    byId("step-title").tabIndex = -1;
    byId("step-title").focus({ preventScroll: true });
  }
  function showTopics(focus = false) {
    byId("guide-topics").classList.add("expanded");
    byId("toggle-topics").setAttribute("aria-expanded", "true");
    if (focus)
      byId("guide-topics").querySelector('[aria-current="page"]')?.focus();
  }
  function selectTopic(topic, focus = true) {
    activeTopic = topic;
    stepIndex = 0;
    byId("guide-topics").replaceChildren(
      ...activeGuide.topics.map((item) => {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = item.title;
        if (item.id === topic.id) button.setAttribute("aria-current", "page");
        button.addEventListener("click", () => selectTopic(item));
        return button;
      }),
    );
    byId("guide-topics").classList.remove("expanded");
    byId("toggle-topics").setAttribute("aria-expanded", "false");
    renderStep();
    document.querySelector(".guide-scroll").scrollTop = 0;
    if (focus) byId("topic-title").focus({ preventScroll: true });
    const comparison = byId("type-comparison");
    comparison.hidden = topic.id !== "choose";
    comparison.replaceChildren();
    if (!comparison.hidden) {
      const choices = content.slides.find(
        (slide) => slide.id === "item-types",
      ).choices;
      choices.forEach((choice, index) => {
        const article = document.createElement("article");
        const title = document.createElement("h4");
        title.textContent = choice.title;
        const text = document.createElement("p");
        text.textContent = choice.text;
        const example = document.createElement("bdi");
        example.textContent = [
          "Project references",
          "TypeScript docs",
          "Today’s tasks",
        ][index];
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = choice.action;
        button.addEventListener("click", () =>
          selectTopic(
            activeGuide.topics.find(
              (item) => item.id === ["folder", "link", "note"][index],
            ),
          ),
        );
        article.append(title, text, example, button);
        comparison.append(article);
      });
    }
  }
  function openGuide(id, trigger, initialStep = 0) {
    activeGuide = content.features.find((feature) => feature.id === id);
    if (!activeGuide || typeof guideDialog.showModal !== "function") {
      showFallback(id);
      return;
    }
    returnFocus = trigger;
    const directTopic =
      id === "item-types" && initialStep >= 2
        ? activeGuide.topics.find(
            (topic) => topic.id === ["folder", "link", "note"][initialStep - 2],
          )
        : null;
    selectTopic(directTopic || activeGuide.topics[0], false);
    if (directTopic) {
      stepIndex = 1;
      renderStep();
    }
    guideDialog.showModal();
    document.querySelector(".guide-scroll").scrollTop = 0;
    setBodyLock();
    document.querySelector(".close-guide").focus();
  }
  function closeGuide() {
    guideDialog.close();
  }
  function zoomImage() {
    const current = byId("step-image");
    byId("enlarged-image").src = current.src;
    byId("enlarged-image").alt = current.alt;
    if (typeof imageDialog.showModal === "function") {
      imageDialog.showModal();
      setBodyLock();
    } else window.open(current.src, "_blank", "noopener");
  }
  function installControls() {
    document.documentElement.classList.add("js-ready");
    document.addEventListener("click", (event) => {
      const trigger = event.target.closest("[data-guide]");
      if (!trigger) return;
      event.preventDefault();
      openGuide(
        trigger.dataset.guide,
        trigger,
        Number(trigger.dataset.step || 0),
      );
    });
    document.querySelectorAll("[data-slide]").forEach((tab) => {
      tab.addEventListener("click", () =>
        updateSlide(Number(tab.dataset.slide)),
      );
      tab.addEventListener("keydown", (event) => {
        let index;
        if (event.key === "Home") index = 0;
        else if (event.key === "End") index = content.slides.length - 1;
        else if (event.key === "ArrowRight")
          index = slideIndex + (language === "ar" ? -1 : 1);
        else if (event.key === "ArrowLeft")
          index = slideIndex + (language === "ar" ? 1 : -1);
        if (index === undefined) return;
        event.preventDefault();
        updateSlide(index, true);
      });
    });
    document
      .querySelector(".slide-arrow.previous")
      .addEventListener("click", () => updateSlide(slideIndex - 1));
    document
      .querySelector(".slide-arrow.next")
      .addEventListener("click", () => updateSlide(slideIndex + 1));
    const screen = document.querySelector(".showcase-screen");
    let touchStart;
    screen.addEventListener(
      "touchstart",
      (event) => {
        touchStart = {
          x: event.touches[0].clientX,
          y: event.touches[0].clientY,
        };
      },
      { passive: true },
    );
    screen.addEventListener(
      "touchend",
      (event) => {
        if (!touchStart) return;
        const dx = event.changedTouches[0].clientX - touchStart.x;
        const dy = event.changedTouches[0].clientY - touchStart.y;
        touchStart = null;
        if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.5)
          updateSlide(slideIndex + (dx < 0 ? 1 : -1));
      },
      { passive: true },
    );
    byId("toggle-topics").addEventListener("click", () => {
      const expanded = byId("guide-topics").classList.toggle("expanded");
      byId("toggle-topics").setAttribute("aria-expanded", String(expanded));
    });
    byId("previous-step").addEventListener("click", () =>
      goToStep(stepIndex - 1),
    );
    byId("next-step").addEventListener("click", () => {
      if (stepIndex === activeTopic.steps.length - 1) showTopics(true);
      else goToStep(stepIndex + 1);
    });
    document
      .querySelector(".close-guide")
      .addEventListener("click", closeGuide);
    byId("zoom-step").addEventListener("click", zoomImage);
    document
      .querySelector(".close-image")
      .addEventListener("click", () => imageDialog.close());
    guideDialog.addEventListener("close", () => {
      setBodyLock();
      returnFocus?.focus({ preventScroll: true });
    });
    imageDialog.addEventListener("close", () => {
      setBodyLock();
      byId("zoom-step").focus({ preventScroll: true });
    });
    [guideDialog, imageDialog].forEach((dialog) =>
      dialog.addEventListener("click", (event) => {
        if (event.target === dialog) {
          const box = dialog.getBoundingClientRect();
          if (
            event.clientX < box.left ||
            event.clientX > box.right ||
            event.clientY < box.top ||
            event.clientY > box.bottom
          )
            dialog.close();
        }
      }),
    );
    const id = location.hash.replace("#guide-", "");
    if (location.hash.startsWith("#guide-"))
      openGuide(id, document.querySelector(`[data-guide="${CSS.escape(id)}"]`));
    else if (location.hash === "#backgrounds" || location.hash === "#sync")
      openGuide(
        location.hash.slice(1),
        document.querySelector(`[data-guide="${location.hash.slice(1)}"]`),
      );
  }
  async function initialize() {
    try {
      const response = await fetch(
        `content-${language}.json?v=20261201-suggestions`,
      );
      if (!response.ok) throw new Error("Guide content unavailable");
      content = await response.json();
      installControls();
    } catch {
      // Native links, details and complete text guides remain available without JavaScript.
      const warning = document.createElement("p");
      warning.className = "load-warning";
      warning.setAttribute("role", "status");
      warning.textContent =
        language === "ar"
          ? "تعذّر تحميل العرض التفاعلي. الشرح الكامل بالصور متاح أسفل الصفحة."
          : "The interactive view could not load. Full illustrated guides are available below.";
      document.querySelector(".fallback-guides").prepend(warning);
    }
  }
  // Drafts stay in page memory; only the user's explicit link opens GitHub.
  function installSuggestions() {
    const form = byId("suggestion-form");
    const preview = byId("suggestion-preview");
    if (!form || !preview) return;
    const fields = ["idea-title", "idea-problem", "idea-solution"].map(byId);
    const link = byId("send-suggestion");
    document.documentElement.classList.add("suggestions-ready");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const [title, problem, solution] = fields.map((field) =>
        field.value.trim(),
      );
      byId("suggestion-error").hidden = !!title && !!problem;
      if (!title || !problem) {
        fields[!title ? 0 : 1].focus();
        return;
      }
      const url = new URL(
        "https://github.com/Eng-MahmoudBasuony/MarkSpace-Guide/issues/new",
      );
      url.searchParams.set("title", `[Feature] ${title}`);
      url.searchParams.set("template", "feature-request.yml");
      url.searchParams.set("use-case", problem);
      url.searchParams.set("behavior", solution);
      link.href = url.href;
      byId("suggestion-preview-title").textContent = title;
      byId("suggestion-preview-problem").textContent = problem;
      byId("suggestion-preview-solution").textContent = solution;
      form.hidden = true;
      preview.hidden = false;
      byId("suggestion-review-title").focus();
    });
    byId("edit-suggestion").addEventListener("click", () => {
      preview.hidden = true;
      link.removeAttribute("href");
      form.hidden = false;
      fields[0].focus();
    });
  }
  installSuggestions();
  // The store badge is independent of walkthrough content and keeps its last confirmed value.
  let checkingRelease = false;
  async function refreshPublishedVersion() {
    if (checkingRelease || document.hidden) return;
    checkingRelease = true;
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 8000);
    try {
      const response = await fetch("release.json", {
        cache: "no-store",
        signal: controller.signal,
      });
      if (!response.ok) return;
      const release = await response.json();
      if (
        release.channel !== "published" ||
        !/^\d{1,5}(?:\.\d{1,5}){2,3}$/.test(release.version) ||
        release.version.split(".").some((part) => Number(part) > 65535)
      )
        return;
      document.querySelectorAll(".release-version").forEach((label) => {
        label.textContent = release.version;
      });
    } catch {
      // A network or provider failure must not replace the server-rendered confirmed version.
    } finally {
      clearTimeout(timeout);
      checkingRelease = false;
    }
  }
  void refreshPublishedVersion();
  setInterval(() => void refreshPublishedVersion(), 5 * 60 * 1000);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) void refreshPublishedVersion();
  });
  initialize();
})();
