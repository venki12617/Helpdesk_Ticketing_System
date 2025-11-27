// Confirm before deleting feedback
function confirmDelete(button) {
  if (confirm("Are you sure you want to delete this feedback?")) {
    let row = button.closest("tr");
    row.remove();
    alert("Feedback deleted successfully!");
  }
}