import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { mkdir } from "node:fs/promises";
const require = createRequire(
  process.env.PLAYWRIGHT_PACKAGE_JSON ||
    new URL("../package.json", import.meta.url),
);
const { chromium, expect } = require("@playwright/test");
const b = await chromium.launch({ headless: true });
const root = fileURLToPath(new URL("..", import.meta.url)).replace(/\/$/, "");
await mkdir(root + "/.preview", { recursive: true });
const base = process.env.GUIDE_URL || "http://127.0.0.1:4179/";
let checks = 0;
try {
  for (const lang of ["ar", "en"])
    for (const width of [360, 768, 1440]) {
      const page = await b.newPage({
        viewport: { width, height: 1050 },
        reducedMotion: "reduce",
      });
      const errors = [];
      page.on("pageerror", (e) => errors.push(e.message));
      await page.goto(base + (lang === "ar" ? "index.html" : "en.html"));
      await expect(page.locator("html")).toHaveClass(/js-ready/);
      await page.evaluate(() => document.fonts.ready);
      await expect(page.locator("h1")).toBeVisible();
      if (
        await page.evaluate(
          () => document.documentElement.scrollWidth > innerWidth + 1,
        )
      )
        throw Error(`Overflow ${lang} ${width}`);
      const tabs = page.locator("[data-slide]");
      for (let i = 0; i < (await tabs.count()); i++) {
        await tabs.nth(i).click();
        await expect(tabs.nth(i)).toHaveAttribute("aria-selected", "true");
        await expect(page.locator("#slide-image")).toHaveJSProperty(
          "complete",
          true,
        );
        checks++;
      }
      await page.locator(".slide-arrow.next").click();
      await expect(tabs.first()).toHaveAttribute("aria-selected", "true");
      await tabs.first().focus();
      await page.keyboard.press("End");
      await expect(tabs.last()).toBeFocused();
      checks++;
      // Direct comparison actions land on the matching independent task.
      await tabs.nth(1).click();
      for (let i = 0; i < 3; i++) {
        const action = page.locator("#slide-choices [data-guide]").nth(i);
        await action.click();
        await expect(page.locator("#guide-dialog")).toBeVisible();
        await expect(
          page.locator("#step-progress button").nth(1),
        ).toHaveAttribute("aria-current", "step");
        await expect(page.locator("#type-comparison")).toBeHidden();
        await page.keyboard.press("Escape");
        await expect(action).toBeFocused();
        checks++;
      }
      const data = await page.evaluate(async () =>
        (await fetch(`content-${document.documentElement.lang}.json`)).json(),
      );
      for (const feature of data.features) {
        const trigger =
          feature.id === "item-types"
            ? page.locator("#slide-guide")
            : page.locator(`.card-foot [data-guide="${feature.id}"]`);
        await trigger.click();
        await expect(page.locator("#guide-dialog")).toBeVisible();
        for (const topic of feature.topics) {
          if (!(await page.locator("#guide-topics").isVisible()))
            await page.locator("#toggle-topics").click();
          await page
            .locator("#guide-topics button")
            .filter({ hasText: topic.title })
            .click();
          await expect(page.locator("#topic-title")).toHaveText(topic.title);
          await expect(page.locator("#previous-step")).toBeDisabled();
          if (topic.id === "choose")
            await expect(page.locator("#type-comparison article")).toHaveCount(
              3,
            );
          for (let i = 0; i < topic.steps.length; i++) {
            await expect(page.locator("#step-title")).toHaveText(
              topic.steps[i].title,
            );
            await expect(
              page.locator("#step-progress button").nth(i),
            ).toHaveAttribute("aria-current", "step");
            await page
              .locator("#step-image")
              .evaluate((image) => image.decode());
            if (i === 0) {
              await page.locator("#zoom-step").click();
              await expect(page.locator("#image-dialog")).toBeVisible();
              await page.keyboard.press("Escape");
              await expect(page.locator("#zoom-step")).toBeFocused();
            }
            if (i < topic.steps.length - 1)
              await page.locator("#next-step").click();
            checks++;
          }
          await page.locator("#next-step").click();
          await expect(
            page.locator("#guide-topics button[aria-current]"),
          ).toBeFocused();
          await expect(page.locator("#guide-dialog")).toBeVisible();
          if (
            await page
              .locator("#guide-dialog")
              .evaluate((el) => el.scrollWidth > el.clientWidth + 1)
          )
            throw Error("Guide overflow");
        }
        if (feature.id === "collections") {
          if (!(await page.locator("#guide-topics").isVisible()))
            await page.locator("#toggle-topics").click();
          await page.locator("#guide-topics button").first().click();
          await page
            .locator("#guide-dialog")
            .screenshot({
              path: root + `/.preview/topics-${lang}-${width}.png`,
            });
        }
        await page.keyboard.press("Escape");
        await expect(trigger).toBeFocused();
      }
      await expect(page.locator("body")).not.toHaveClass(/modal-open/);
      checks++;
      await page.locator(".faq summary").first().click();
      await expect(page.locator(".faq details").first()).toHaveAttribute(
        "open",
        "",
      );
      await page.evaluate(() => scrollTo(0, document.body.scrollHeight));
      await page.locator(".signature img").evaluate((i) => i.decode());
      const broken = await page
        .locator("img[src]")
        .evaluateAll((xs) =>
          xs.filter((i) => i.complete && !i.naturalWidth).map((i) => i.src),
        );
      if (broken.length) throw Error("Broken " + broken.join());
      if (errors.length) throw Error(errors.join());
      await page.goto(base + (lang === "ar" ? "index.html" : "en.html"));
      await page.locator("html.js-ready").waitFor();
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({
        path: root + "/.preview/implemented-" + lang + "-" + width + ".png",
        fullPage: true,
      });
      await page.close();
    }
  // Failure and no-script fallback remain usable.
  for (const mode of ["no-js", "content-failure"]) {
    const ctx = await b.newContext({ javaScriptEnabled: mode !== "no-js" });
    const page = await ctx.newPage();
    if (mode === "content-failure")
      await page.route("**/content-ar.json*", (r) => r.abort());
    await page.goto(base);
    await page.locator(".card-foot [data-guide=sessions]").click();
    await expect(page.locator("#guide-sessions")).toBeInViewport();
    if (mode === "content-failure")
      await expect(page.locator(".load-warning")).toBeVisible();
    await page.locator("#guide-sessions summary").click();
    await expect(page.locator("#guide-sessions")).toHaveAttribute("open", "");
    await ctx.close();
    checks++;
  }
  // Direct links preserve old guide URLs.
  for (const hash of ["#backgrounds", "#sync", "#guide-sessions"]) {
    const page = await b.newPage();
    await page.goto(base + hash);
    await expect(page.locator("#guide-dialog")).toBeVisible();
    await page.keyboard.press("Escape");
    await page.close();
    checks++;
  }
  console.log(
    "PASS: " +
      checks +
      " interaction checks; AR/EN × 360/768/1440; every guide and step, image zoom, Escape/focus, carousel keyboard, FAQ, no overflow/broken images, no-JS/content failure and direct links.",
  );
} finally {
  await b.close();
}
