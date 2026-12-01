import { createRequire } from "node:module";
const require = createRequire(
  process.env.PLAYWRIGHT_PACKAGE_JSON || new URL("../package.json", import.meta.url),
);
const { chromium, expect } = require("@playwright/test");
const browser = await chromium.launch({ headless: true });
const base = process.env.GUIDE_URL || "http://127.0.0.1:4179/";
let checks = 0;
try {
  for (const lang of ["ar", "en"])
    for (const width of [360, 768, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 1050 } });
      await page.goto(base + (lang === "ar" ? "" : "en.html"));
      await expect(page.locator("html")).toHaveClass(/suggestions-ready/);
      await page.locator('.nav-links [href="#suggestions"]').click();
      await expect(page.locator("#suggestions")).toBeInViewport();
      await expect(page.locator("#suggestion-form")).toBeVisible();
      await page.locator("#suggestion-form [type=submit]").click();
      await expect(page.locator("#suggestion-preview")).toBeHidden();
      await page.locator("#idea-title").fill("   ");
      await page.locator("#idea-problem").fill(" ");
      await page.locator("#suggestion-form [type=submit]").click();
      await expect(page.locator("#suggestion-error")).toBeVisible();
      const title =
        lang === "ar" ? "ترتيب روابط المشروع" : "Organize project links";
      const problem =
        "I open the same project links every morning. <script>alert(1)</script> & ?";
      await page.locator("#idea-title").fill(title);
      await page.locator("#idea-problem").fill(problem);
      await page
        .locator("#idea-solution")
        .fill("Open selected links in order.\nKeep existing tabs.");
      await page.locator("#suggestion-form [type=submit]").click();
      await expect(page.locator("#suggestion-preview")).toBeVisible();
      await expect(page.locator("#suggestion-review-title")).toBeFocused();
      await expect(page.locator("#suggestion-preview-problem")).toHaveText(
        problem,
      );
      expect(await page.locator("#suggestion-preview script").count()).toBe(0);
      const url = new URL(
        await page.locator("#send-suggestion").getAttribute("href"),
      );
      expect(url.origin).toBe("https://github.com");
      expect(url.pathname).toBe(
        "/Eng-MahmoudBasuony/MarkSpace-Guide/issues/new",
      );
      expect(url.searchParams.get("title")).toBe("[Feature] " + title);
      expect(url.searchParams.get("use-case")).toBe(problem);
      expect(url.searchParams.get("template")).toBe("feature-request.yml");
      expect(url.searchParams.get("behavior")).toContain("\n");
      // No click/creation is performed: the final submission belongs to the visitor.
      await page.locator("#edit-suggestion").click();
      await expect(page.locator("#idea-title")).toBeFocused();
      await expect(page.locator("#idea-problem")).toHaveValue(problem);
      await expect(page.locator("#send-suggestion")).not.toHaveAttribute(
        "href",
      );
      // URL encoding remains bounded for the maximum Arabic draft.
      await page.locator("#idea-title").fill("ف".repeat(80));
      await page.locator("#idea-problem").fill("ف".repeat(280));
      await page.locator("#idea-solution").fill("ف".repeat(280));
      await page.locator("#suggestion-form [type=submit]").click();
      expect(
        (await page.locator("#send-suggestion").getAttribute("href")).length,
      ).toBeLessThan(7000);
      expect(
        await page.evaluate(
          () => document.documentElement.scrollWidth <= innerWidth + 1,
        ),
      ).toBe(true);
      await page.locator("#edit-suggestion").click();
      await page.locator("#idea-title").fill(title);
      await page
        .locator("#idea-problem")
        .fill(
          lang === "ar"
            ? "بفتح نفس المراجع كل يوم وعاوز أوصل لها بخطوات أقل."
            : "I open the same references daily and want fewer steps.",
        );
      await page.locator("#idea-solution").fill("");
      await page
        .locator("#suggestions")
        .screenshot({ path: `.preview/suggestions-${lang}-${width}.png` });
      await page.locator("#suggestion-form [type=submit]").click();
      await page
        .locator("#suggestions")
        .screenshot({
          path: `.preview/suggestion-review-${lang}-${width}.png`,
        });
      checks += 12;
      await page.close();
    }
  for (const mode of ["no-js", "content-failure"]) {
    const context = await browser.newContext({
      javaScriptEnabled: mode !== "no-js",
    });
    const p = await context.newPage();
    if (mode === "content-failure")
      await p.route("**/content-*.json*", (r) => r.abort());
    await p.goto(base);
    await expect(p.locator('#suggestions a[href*="issues/new"]')).toBeVisible();
    if (mode === "content-failure")
      await expect(p.locator("#suggestion-form")).toBeVisible();
    else await expect(p.locator("#suggestion-form")).toBeHidden();
    await context.close();
    checks++;
  }
  console.log(
    `PASS: ${checks} suggestion checks; AR/EN, responsive navigation/forms, validation, preview/edit, safe bounded prefill URLs, no automatic sending, no-script/content-failure fallback.`,
  );
} finally {
  await browser.close();
}
