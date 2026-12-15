const themeToggle = document.getElementById('theme-toggle');
const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
let hasSavedTheme = false;

try { hasSavedTheme = localStorage.getItem('darkMode') !== null; } catch {}

function setTheme(isDark) {
  document.documentElement.classList.toggle('dark-mode', isDark);
  themeToggle.checked = isDark;
}

setTheme(document.documentElement.classList.contains('dark-mode'));

themeToggle.addEventListener('change', () => {
  hasSavedTheme = true;
  setTheme(themeToggle.checked);
  try { localStorage.setItem('darkMode', String(themeToggle.checked)); } catch {}
});

systemTheme.addEventListener('change', event => {
  if (!hasSavedTheme) setTheme(event.matches);
});
