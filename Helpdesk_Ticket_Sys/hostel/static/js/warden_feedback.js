// Function to handle delete confirmation
function deleteFeedback(button) {
  const confirmDelete = confirm("🗑️ Are you sure you want to delete this feedback?");
  if (confirmDelete) {
    const row = button.closest("tr");
    row.remove();
    alert("✅ Feedback deleted successfully!");
  }
}