document.getElementById("ticketForm").addEventListener("submit", function (event) {
  event.preventDefault();

  alert("Ticket submitted successfully!");
  // Later you can connect this to Django backend using AJAX or form submission
});