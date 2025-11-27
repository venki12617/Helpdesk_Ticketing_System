// Delete Resolved Ticket Function
function deleteTicket(button) {
  if (confirm("🗑️ Are you sure you want to delete this resolved ticket?")) {
    const row = button.closest("tr");
    row.remove();
    alert("✅ Ticket deleted successfully!");
  }
}