let modal = document.getElementById("updateModal");
let ticketIdSpan = document.getElementById("modalTicketId");
let selectedRow = null;

function openModal(ticketId) {
  modal.style.display = "flex";
  ticketIdSpan.textContent = ticketId;
  selectedRow = Array.from(document.querySelectorAll("td")).find(td => td.textContent === ticketId)?.parentElement;
}

function closeModal() {
  modal.style.display = "none";
  document.getElementById("remarks").value = "";
}

function saveUpdate() {
  const status = document.getElementById("statusSelect").value;
  const remarks = document.getElementById("remarks").value;

  if (selectedRow) {
    const statusCell = selectedRow.querySelector(".status");
    statusCell.textContent = status;
    statusCell.className = `status ${status.toLowerCase().replace(" ", "")}`;
  }

  alert(`Ticket updated to "${status}" with remark: "${remarks}"`);
  closeModal();
}

function resolveTicket(button) {
  let row = button.closest("tr");
  let status = row.querySelector(".status");
  status.textContent = "Resolved";
  status.className = "status resolved";
  alert("Ticket marked as resolved!");
}

// Close modal when clicking outside
window.onclick = function(e) {
  if (e.target === modal) closeModal();
};