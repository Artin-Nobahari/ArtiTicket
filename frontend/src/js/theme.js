document.addEventListener("alpine:init", () => {
  Alpine.data("themeSwitcher", () => ({
    open: false,

    theme: localStorage.getItem("theme") || "system",

    init() {
      this.applyTheme();

      window
        .matchMedia("(prefers-color-scheme: dark)")
        .addEventListener("change", () => {
          if (this.theme === "system") {
            this.applyTheme();
          }
        });
    },

    setTheme(value) {
      this.theme = value;

      localStorage.setItem("theme", value);

      this.applyTheme();
      this.open = false;
    },

    applyTheme() {
      const systemTheme = window.matchMedia(
        "(prefers-color-scheme: dark)",
      ).matches;

      const activeTheme =
        this.theme === "system" ? (systemTheme ? "dark" : "light") : this.theme;

      document.documentElement.dataset.theme = activeTheme;
    },
  }));
});
