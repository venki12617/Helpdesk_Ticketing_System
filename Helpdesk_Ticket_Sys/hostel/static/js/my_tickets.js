document.addEventListener("DOMContentLoaded", () => {
  const deleteButtons = document.querySelectorAll(".delete-btn");

  // Create a popup message container
  const popup = document.createElement("div");
  popup.classList.add("popup-message");
  document.body.appendChild(popup);

  deleteButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const ticket = btn.closest(".ticket");
      const confirmed = confirm("Are you sure you want to delete this ticket?");
      if (confirmed) {
        // Remove the ticket
        ticket.remove();

        // Show success message
        popup.textContent = "✅ Ticket deleted successfully!";
        popup.classList.add("show");

        // Hide after 3 seconds
        setTimeout(() => {
          popup.classList.remove("show");
        }, 3000);
      }
    });
  });
});