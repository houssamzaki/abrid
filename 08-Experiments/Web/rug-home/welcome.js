document.querySelectorAll('a[href^="#"]').forEach(link=>link.addEventListener("click",event=>{const target=document.getElementById(link.hash.slice(1));if(target){event.preventDefault();target.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});}}));

const themeToggle = document.querySelector(".theme-toggle");
const savedTheme = localStorage.getItem("abrid-theme");
if (savedTheme === "dark") document.body.classList.add("theme-dark");
function updateThemeButton() {
  const dark = document.body.classList.contains("theme-dark");
  themeToggle?.setAttribute("aria-pressed", String(dark));
  themeToggle?.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
  if (themeToggle) themeToggle.innerHTML = dark ? "☀ <span>Light mode</span>" : "◐ <span>Dark mode</span>";
}
themeToggle?.addEventListener("click", () => {
  document.body.classList.toggle("theme-dark");
  localStorage.setItem("abrid-theme", document.body.classList.contains("theme-dark") ? "dark" : "light");
  updateThemeButton();
});
updateThemeButton();

const navToggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".nav nav");
navToggle?.addEventListener("click", () => {
  const open = nav?.classList.toggle("active");
  navToggle.classList.toggle("active", open);
  navToggle.setAttribute("aria-expanded", String(open));
});

document.querySelectorAll("body *").forEach((element) => {
  element.childNodes.forEach((node) => {
    if (node.nodeType === Node.TEXT_NODE) node.nodeValue = node.nodeValue.replace(/\bRug\b/g, "Abrid");
  });
});
