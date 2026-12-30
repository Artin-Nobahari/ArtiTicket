(() => {
  localStorage.getItem("accent") || "default"
    ? ((document.documentElement.dataset.accent = "default"),
      localStorage.setItem("accent", "default"))
    : (document.documentElement.dataset.accent =
        localStorage.getItem("accent"));
})();
