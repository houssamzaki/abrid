const themeButton = document.querySelector('.theme');
const preview = document.querySelector('.chat-preview iframe');
let theme = 'light';
try { theme = localStorage.getItem('abrid-hero-theme') || 'light'; } catch {}

function applyTheme() {
  const dark = theme === 'dark';
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  themeButton.setAttribute('aria-pressed', String(dark));
  themeButton.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
  themeButton.innerHTML = dark ? '☀ <span>Light mode</span>' : '◐ <span>Dark mode</span>';
  try { preview.contentDocument.body.classList.toggle('light-mode', !dark); } catch {}
}
preview.addEventListener('load', applyTheme);
themeButton.addEventListener('click', () => {
  theme = theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('abrid-hero-theme', theme); } catch {}
  applyTheme();
});
applyTheme();
