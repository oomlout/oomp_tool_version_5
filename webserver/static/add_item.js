document.addEventListener("DOMContentLoaded", () => {
  const familySelect = document.getElementById("family-select");
  if (!familySelect) {
    return;
  }

  familySelect.addEventListener("change", () => {
    familySelect.form.submit();
  });
});

const model = document.querySelector("#model-kind");
if (model) {
  const updateOptions = () => {
    const group = document.querySelector("#tool-model");
    group.hidden = group.disabled = model.value === "catalogue";
    group.querySelectorAll("[data-inputs]").forEach((row) => {
      row.hidden = row.dataset.inputs !== model.value;
    });
  };
  model.addEventListener("change", updateOptions);
  updateOptions();
}
