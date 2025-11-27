let currentTicketId = "";

function openAssignModal(ticketId) {
  currentTicketId = ticketId;
  document.getElementById("modalTicketId").textContent = ticketId;
  document.getElementById("assignModal").style.display = "flex";
}

function closeModal() {
  document.getElementById("assignModal").style.display = "none";
}

function assignWarden() {
  const warden = document.getElementById("wardenSelect").value;
  alert(`Ticket ${currentTicketId} assigned to ${warden}`);
  closeModal();
}

function resolveTicket(button) {
  const row = button.closest("tr");
  const statusCell = row.querySelector(".status");
  statusCell.textContent = "Resolved";
  statusCell.className = "status resolved";
}

function deleteTicket(button) {
  if (confirm("Are you sure you want to delete this ticket?")) {
    const row = button.closest("tr");
    row.remove();
  }
}