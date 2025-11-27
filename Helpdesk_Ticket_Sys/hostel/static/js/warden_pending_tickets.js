// Start Work Function
function startWork(button) {
  const row = button.closest("tr");
  const statusCell = row.querySelector(".status");
  statusCell.textContent = "In Progress";
  statusCell.className = "status progress";
  alert("✅ Ticket marked as In Progress!");
}

// Resolve Ticket
function resolveTicket(button) {
  const row = button.closest("tr");
  const statusCell = row.querySelector(".status");
  statusCell.textContent = "Resolved";
  statusCell.className = "status resolved";
  alert("🎉 Ticket resolved successfully!");
}

// Delete Ticket
function deleteTicket(button) {
  if (confirm("Are you sure you want to delete this ticket?")) {
    const row = button.closest("tr");
    row.remove();
    alert("🗑️ Ticket deleted successfully!");
  }
}