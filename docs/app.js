const root = document.documentElement,
  ru = root.lang === "ru",
  theme = document.querySelector("#theme");
function setTheme(dark) {
  root.classList.toggle("dark", dark);
  theme.setAttribute("aria-pressed", String(dark));
}
setTheme(
  (localStorage.theme ||
    (matchMedia("(prefers-color-scheme:dark)").matches ? "dark" : "light")) ===
    "dark",
);
theme.onclick = () => {
  setTheme(!root.classList.contains("dark"));
  localStorage.theme = root.classList.contains("dark") ? "dark" : "light";
};
const tabs = document.querySelectorAll(".tabs button");
tabs.forEach(
  (tab, i) =>
    (tab.onclick = () => {
      tabs.forEach((b) => b.setAttribute("aria-pressed", String(tab === b)));
      document
        .querySelectorAll("article")
        .forEach((a, j) => (a.hidden = i !== j));
      document.querySelector(".demo>button").dataset.copy = "ex" + i;
    }),
);
const message = document.querySelector("[role=status]");
let timer;
document.querySelectorAll("[data-copy]").forEach(
  (button) =>
    (button.onclick = async () => {
      const el = document.getElementById(button.dataset.copy);
      try {
        await navigator.clipboard.writeText(el.innerText.trim());
        message.textContent = ru ? "Скопировано" : "Copied";
      } catch {
        const range = document.createRange();
        range.selectNodeContents(el);
        const s = getSelection();
        s.removeAllRanges();
        s.addRange(range);
        message.textContent = ru
          ? "Скопируйте выделенный текст"
          : "Copy the selected text";
      }
      clearTimeout(timer);
      timer = setTimeout(() => (message.textContent = ""), 2500);
    }),
);
