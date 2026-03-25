document.addEventListener("DOMContentLoaded", function () {
  var buttons = document.querySelectorAll("[data-faq-toggle]");

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      var answer = button.nextElementSibling;
      if (!answer) return;

      var expanded = button.getAttribute("aria-expanded") === "true";
      button.setAttribute("aria-expanded", expanded ? "false" : "true");
      answer.hidden = expanded;
    });
  });
});
