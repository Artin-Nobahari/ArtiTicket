document.addEventListener("alpine:init", () => {
  Alpine.store("modal", {
    open: false,
    title: "",

    async show(url, title) {
      this.title = title;
      this.open = true;

      const response = await fetch(url);

      if (!response.ok) {
        throw new Error("Failed to load modal");
      }

      const html = await response.text();

      const container = document.querySelector('[x-ref="modalContent"]');

      container.innerHTML = html;

      Alpine.initTree(container);
    },

    close() {
      this.open = false;
    },
  });
});
