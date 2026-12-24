try {
  document.documentElement.dataset.mode =
    localStorage.getItem("guide-mode") ||
    (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
} catch {}
document.addEventListener("click", (e) => {
  if (!e.target.closest("[data-theme]")) return;
  const root = document.documentElement;
  root.dataset.mode = root.dataset.mode === "dark" ? "light" : "dark";
  try {
    localStorage.setItem("guide-mode", root.dataset.mode);
  } catch {}
});
document.addEventListener("DOMContentLoaded", () => {
  const resume = document.getElementById("continue-guide");
  if (!resume) return;
  try {
    const [key, step] = localStorage.getItem("guide-place").split("#");
    const link = Array.from(document.querySelectorAll(".directory a")).find(
      (a) => a.pathname.endsWith("/" + key + ".html"),
    );
    if (!link) return;
    resume.href =
      link.href + (step && /^step-\d+$/.test(step) ? "#" + step : "");
    resume.append(link.textContent);
    resume.hidden = false;
  } catch {}
});
