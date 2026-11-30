(() => {
  const nav = document.currentScript.parentElement;
  const select = nav.querySelector("select");

  select.addEventListener("change", () => location.assign(select.value));
  window.addEventListener("pageshow", () => {
    select.value = select.querySelector("[selected]").value;
  });

  nav.querySelector(".language-links").hidden = true;
  select.labels[0].hidden = false;
})();
