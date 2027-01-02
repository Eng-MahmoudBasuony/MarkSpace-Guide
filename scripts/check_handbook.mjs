import { createRequire } from "node:module";
import { mkdir } from "node:fs/promises";
import assert from "node:assert/strict";
const { chromium, expect } = createRequire(
  process.env.PLAYWRIGHT_PACKAGE_JSON ||
    new URL("../package.json", import.meta.url),
)("@playwright/test");
const base = process.env.GUIDE_URL || "http://127.0.0.1:4179/";
const browser = await chromium.launch();
await mkdir(".preview", { recursive: true });
let count = 0;
try {
  for (const lang of ["en", "ar"]) {
    const prefix = base + lang + "/";
    for (const width of [320, 390, 768, 1024, 1440, 1809, 2560]) {
      const p = await browser.newPage({
        viewport: { width, height: 840 },
        colorScheme: width === 390 ? "dark" : "light",
      });
      const errors = [];
      p.on("pageerror", (e) => errors.push(e.message));
      p.on("response", (r) => {
        if (r.status() >= 400) errors.push(r.url());
      });
      await p.goto(base + (lang === "ar" ? "index.html" : "en.html"));
      await p.evaluate(() => document.fonts.ready);
      assert(
        await p.evaluate(
          () => document.documentElement.scrollWidth <= innerWidth,
        ),
        lang + " landing " + width,
      );
      await p.screenshot({ path: ".preview/landing-" + lang + width + ".jpg" });
      const topics = await p
        .locator(".directory a")
        .evaluateAll((as) => as.map((a) => a.href));
      assert.equal(topics.length, 23);
      assert.equal(new Set(topics).size, 23);
      for (const key of ["spaces", "private"]) {
        assert(topics.includes(prefix + key + ".html"));
      }
      for (const url of topics) {
        await p.goto(url);
        await p.evaluate(() => document.fonts.ready);
        assert(
          await p.evaluate(
            () => document.documentElement.scrollWidth <= innerWidth,
          ),
          url + " overflow " + width,
        );
        await expect(p.locator("h1")).toBeVisible();
        assert.equal(await p.locator("[aria-current=page]").count(), 1);
        await p.evaluate(async () =>
          Promise.all(
            [...document.querySelectorAll("img[src]")].map((i) => {
              i.loading = "eager";
              return i.decode();
            }),
          ),
        );
        if (width >= 1024) {
          assert(
            await p.evaluate(() => {
              const boxes = ["#topics", "main"].map((s) =>
                document.querySelector(s).getBoundingClientRect(),
              );
              const left = Math.min(...boxes.map((b) => b.left));
              const right =
                document.documentElement.clientWidth -
                Math.max(...boxes.map((b) => b.right));
              return (
                Math.abs(left - right) < 2 &&
                (innerWidth > 1920 || left < innerWidth * 0.1)
              );
            }),
            url + " unbalanced gutters " + width,
          );
        }
        if (url.endsWith("/spaces.html") || url.endsWith("/private.html") || url.endsWith("/quick.html")) {
          const stems = url.endsWith("/spaces.html")
            ? ["spaces-switcher", "spaces-templates", "spaces-shortcuts", "spaces-menu", "spaces-direct"]
            : url.endsWith("/quick.html")
              ? ["workspace", "picker", "quick-visibility"]
              : ["private-create", "private-visibility", "private-cards", "private-customize", "private-grid", "private-search"];
          assert.deepEqual(
            await p.locator(".instructions img").evaluateAll(images => images.map(i => i.getAttribute("src"))),
            stems.map(stem => "../assets/v2/" + stem + "-" + lang + ".jpg"),
          );
        }
        if (url.endsWith("/backgrounds.html")) {
          await expect(p.locator('main a[href="providers.html#unsplash"]')).toBeVisible();
        }
        if (url.endsWith("/providers.html")) {
          await p.locator('main a[href="#unsplash"]').click();
          await expect(p.locator("#unsplash h2")).toBeInViewport();
          assert.equal(await p.locator("#unsplash .key-row").count(), 5);
          assert.equal(await p.locator("#unsplash .zoom").count(), 2);
          await expect(p.locator("#unsplash .key-example b").last()).toContainText("Access Key");
          await p.locator("#unsplash .zoom").last().click();
          await expect(p.locator("dialog img")).toHaveAttribute("src", new RegExp("unsplash-" + lang));
          await p.keyboard.press("Escape");
        }
        const illustrated = await p.locator(".instructions li").evaluateAll(rows =>
          rows.length > 0 && rows.every(row => {
            const media = row.querySelector("figure");
            if (!media || !media.offsetWidth || media.scrollWidth > media.clientWidth + 1) return false;
            const img = media.querySelector("img");
            return img ? img.naturalWidth > 0 && img.alt.length > 0 &&
              img.closest("a").href === img.src : media.querySelectorAll("b").length >= 2;
          })
        );
        assert(illustrated, url + " step illustration " + width);
        const layoutOK = await p.evaluate(() => {
          const size = (selector) =>
            parseFloat(
              getComputedStyle(document.querySelector(selector)).fontSize,
            );
          const marker = document.querySelector("li a").getBoundingClientRect();
          const heading = document
            .querySelector("li h3")
            .getBoundingClientRect();
          const rtl = document.dir === "rtl";
          return (
            (rtl ? marker.left > heading.right : marker.right < heading.left) &&
            size("h1") > size("h2") &&
            size("h2") > size("li h3") &&
            size("li h3") > size("li p") &&
            !document.title.includes("<bdi") &&
            !!document.querySelector("meta[name=description]").content
          );
        });
        assert(layoutOK, url + " typography " + width);
        await p.addStyleTag({
          content:
            "main *{line-height:1.5!important;word-spacing:.16em!important}main p{margin-block-end:2em!important}main :lang(en){letter-spacing:.12em!important}",
        });
        assert(
          await p.evaluate(
            () => document.documentElement.scrollWidth <= innerWidth,
          ),
          url + " spacing " + width,
        );
        count++;
      }
      await p.goto(prefix + "pomodoro.html#step-2");
      await expect(p.locator("#step-2")).toBeInViewport();
      await p.locator("#lang").click();
      assert(p.url().endsWith("/pomodoro.html#step-2"));
      await p.goto(prefix + "pomodoro.html");
      await p.screenshot({ path: ".preview/reader-" + lang + width + ".jpg" });
      await p.locator(".zoom").first().click();
      await expect(p.locator("dialog")).toBeVisible();
      await p.locator("#next").click();
      await expect(p.locator("dialog img")).toHaveAttribute(
        "src",
        /pomodoro-2-/,
      );
      await p.keyboard.press("Escape");
      await expect(p.locator(".zoom").first()).toBeFocused();
      if (width <= 800) await p.locator("#toggle").click();
      await p.locator("input").fill("zzzzz");
      await expect(p.locator("[role=status]")).toBeVisible();
      if (width <= 800) {
        await p.keyboard.press("Tab");
        await p.keyboard.press("Tab");
        assert(
          await p.evaluate(
            () =>
              document.querySelector("main").inert &&
              !document.activeElement.closest("main"),
          ),
        );
      }
      await p.locator("input").fill("pomodoro");
      await expect(p.locator("[data-key=pomodoro]")).toBeVisible();
      if (width <= 800) {
        await p.keyboard.press("Escape");
        await expect(p.locator("main")).toHaveJSProperty("inert", false);
      }
      await p.locator("[data-theme]").click();
      const mode = await p.locator("html").getAttribute("data-mode");
      await p.goto(prefix + "backups.html");
      await expect(p.locator("html")).toHaveAttribute("data-mode", mode);
      await expect(p.locator("#resume")).toHaveAttribute(
        "href",
        /pomodoro.html/,
      );
      assert.deepEqual(errors, []);
      await p.close();
    }
    const plain = await browser.newPage({
      javaScriptEnabled: false,
      viewport: { width: 360, height: 720 },
    });
    await plain.goto(prefix + "sync.html");
    await expect(plain.locator("nav")).toBeVisible();
    await expect(plain.locator("li").first()).toBeVisible();
    await plain.close();
  }
  console.log(
    count,
    "reader layouts passed, plus navigation, zoom, preferences, search and native fallback",
  );
} finally {
  await browser.close();
}
