// Handle Feedback Form Submission
document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("feedbackForm");
  const popup = document.getElementById("successPopup");
  const okBtn = document.getElementById("okBtn");

  form.addEventListener("submit", function (e) {
    e.preventDefault(); // Stop real form submission

    // (Optional) You can collect data here if needed
    const name = document.getElementById("name").value;
    const rating = document.getElementById("rating").value;
    const comments = document.getElementById("comments").value;

    if (name && rating && comments) {
      // Show success popup
      popup.style.display = "flex";
    }
  });

  okBtn.addEventListener("click", function () {
    popup.style.display = "none";
    // Redirect back to student dashboard
    window.location.href = "/student-dashboard/";
  });
});