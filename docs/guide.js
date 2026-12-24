document.documentElement.classList.add("js");
const pick = (s) => document.querySelector(s);
const menu = pick("#toggle"),
  nav = pick("#topics"),
  search = pick("input");
function showMenu(open) {
  menu.setAttribute("aria-expanded", String(open));
  nav.classList.toggle("open", open);
  pick("main").inert = open;
  if (open) search.focus();
  else menu.focus();
}
matchMedia("(max-width:800px)").addEventListener("change", () => {
  if (nav.classList.contains("open")) {
    showMenu(false);
    if (!menu.offsetHeight) search.focus();
  }
});
menu.onclick = () => showMenu(!nav.classList.contains("open"));
document.addEventListener("keydown", (e) => {
  if (
    e.key === "Escape" &&
    !pick("dialog").open &&
    nav.classList.contains("open")
  )
    showMenu(false);
});
const links = [...nav.querySelectorAll("[data-key]")];
const normalize = (s) =>
  s
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u064B-\u065F\u0300-\u036f]/g, "")
    .replace(/ى/g, "ي");
let index = {};
function filter() {
  const terms = normalize(search.value.trim()).split(/\s+/);
  for (const link of links) {
    const haystack = normalize(
      JSON.stringify(index[link.dataset.key] || link.textContent) +
        " " +
        link.dataset.key,
    );
    link.hidden = !terms.every((word) => haystack.includes(word));
  }
  for (const group of nav.querySelectorAll("details")) {
    group.hidden = !group.querySelector("a:not([hidden])");
    if (search.value) group.open = true;
  }
  pick("[role=status]").hidden = links.some((a) => !a.hidden);
}
search.oninput = filter;
fetch("search.json")
  .then((r) => r.json())
  .then((data) => {
    index = data;
    filter();
  })
  .catch(() => {});
const active = pick("[aria-current]");
function revealTopic() {
  if (!nav.clientHeight) return;
  const group = active.closest("details");
  if (active.offsetTop >= nav.clientHeight - 65)
    nav.scrollTop = Math.max(0, group.offsetTop - 82);
}
const topic = document.body.dataset.topic;
function remember() {
  pick("#lang").hash = location.hash;
  const step = location.hash.match(/^#step-\d+$/)?.[0] || "";
  try {
    localStorage.setItem("guide-place", topic + step);
  } catch {}
}
try {
  const [key, step] = localStorage.getItem("guide-place").split("#");
  const link = links.find((a) => a.dataset.key === key);
  if (link && (key !== topic || (step && !location.hash))) {
    const resume = pick("#resume");
    resume.href =
      link.href + (step && /^step-\d+$/.test(step) ? "#" + step : "");
    resume.append(link.textContent);
    resume.hidden = false;
    nav.insertBefore(resume, pick("details"));
  }
} catch {}
revealTopic();
window.addEventListener("hashchange", remember);
remember();
const observer = new IntersectionObserver(
  (entries) => {
    for (const entry of entries)
      if (entry.isIntersecting) {
        try {
          localStorage.setItem("guide-place", topic + "#" + entry.target.id);
        } catch {}
      }
  },
  { rootMargin: "-20% 0px -50% 0px" },
);
document.querySelectorAll("li").forEach((el) => observer.observe(el));
const dialog = pick("dialog"),
  image = pick("dialog img"),
  gallery = [...document.querySelectorAll(".zoom")];
let current = 0;
function view(i) {
  current = (i + gallery.length) % gallery.length;
  const link = gallery[current];
  image.src = link.href;
  image.alt = link.querySelector("img").alt;
  image.classList.remove("full");
  pick("dialog span").textContent = link.nextElementSibling.textContent;
}
gallery.forEach(
  (a, i) =>
    (a.onclick = (e) => {
      if (e.ctrlKey || e.metaKey) return;
      e.preventDefault();
      view(i);
      dialog.showModal();
    }),
);
image.onclick = () => image.classList.toggle("full");
pick("#prev").onclick = () => view(current - 1);
pick("#next").onclick = () => view(current + 1);
pick("#prev").hidden = pick("#next").hidden = gallery.length === 1;
dialog.onkeydown = (e) => {
  if (["ArrowLeft", "ArrowRight"].includes(e.key))
    view(
      current +
        ((e.key === "ArrowRight") === (document.dir === "ltr") ? 1 : -1),
    );
};
dialog.onclick = (e) => {
  if (e.target === dialog) dialog.close();
};
