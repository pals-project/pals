// Make the "Toggle primary sidebar" button in the article header work.
//
// The page has two `.primary-toggle` buttons: pydata-sphinx-theme's navbar
// button (first in the DOM, hidden by sphinx-book-theme) and
// sphinx-book-theme's button in the article header (the one readers see).
// Both themes attach their click handlers with
// `document.querySelector(".primary-toggle")`, which returns only the first,
// hidden button, so clicking the visible one does nothing.
//
// This forwards clicks on every other `.primary-toggle` to the first one, so
// the themes' own handlers run: on wide screens sphinx-book-theme collapses
// the sidebar, on narrow screens pydata-sphinx-theme opens it as a dialog.

(function () {
  "use strict";

  function wire() {
    var toggles = document.querySelectorAll(".primary-toggle");
    if (toggles.length < 2) {
      return;
    }
    var target = toggles[0];
    Array.prototype.slice.call(toggles, 1).forEach(function (btn) {
      btn.addEventListener("click", function (event) {
        event.preventDefault();
        event.stopPropagation();
        btn.blur(); // dismiss the button's tooltip
        target.click();
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", wire);
  } else {
    wire();
  }
})();
