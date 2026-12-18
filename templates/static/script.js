// Student Result Prediction System
// script.js

document.addEventListener("DOMContentLoaded", function () {
  const form = document.querySelector("form");

  if (form) {
    form.addEventListener("submit", function (event) {
      const studyHours = parseFloat(
        document.getElementsByName("study_hours")[0].value,
      );
      const attendance = parseFloat(
        document.getElementsByName("attendance")[0].value,
      );
      const previousMarks = parseFloat(
        document.getElementsByName("previous_marks")[0].value,
      );
      const assignments = parseInt(
        document.getElementsByName("assignments")[0].value,
      );
      const sleepHours = parseFloat(
        document.getElementsByName("sleep_hours")[0].value,
      );

      // Validation

      if (studyHours < 0 || studyHours > 24) {
        alert("Study Hours must be between 0 and 24.");
        event.preventDefault();
        return;
      }

      if (attendance < 0 || attendance > 100) {
        alert("Attendance must be between 0 and 100.");
        event.preventDefault();
        return;
      }

      if (previousMarks < 0 || previousMarks > 100) {
        alert("Previous Marks must be between 0 and 100.");
        event.preventDefault();
        return;
      }

      if (assignments < 0 || assignments > 10) {
        alert("Assignments must be between 0 and 10.");
        event.preventDefault();
        return;
      }

      if (sleepHours < 0 || sleepHours > 12) {
        alert("Sleep Hours must be between 0 and 12.");
        event.preventDefault();
        return;
      }

      alert("Prediction is being processed...");
    });
  }
});
