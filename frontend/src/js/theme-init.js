(() => {
  const theme = localStorage.getItem("theme") || "system";

  const isDark = window.matchMedia(
    "(prefers-color-scheme: dark)"
  ).matches;

  document.documentElement.dataset.theme =
    theme === "system" ? (isDark ? "dark" : "light", localStorage.setItem('theme', theme)) : theme;
})();