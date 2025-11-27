document.addEventListener("DOMContentLoaded", function () {
  const modal = document.getElementById("wardenModal");
  const addBtn = document.getElementById("addWardenBtn");
  const closeBtn = document.querySelector(".close");
  const editBtns = document.querySelectorAll(".edit-btn");
  const deleteBtns = document.querySelectorAll(".delete-btn");
  const confirmBox = document.getElementById("confirmBox");
  const confirmYes = document.getElementById("confirmYes");
  const confirmNo = document.getElementById("confirmNo");
  const modalTitle = document.getElementById("modalTitle");
  const form = modal.querySelector("form");
  let rowToDelete = null;

  // Open Add Modal
  addBtn.onclick = function () {
    modal.style.display = "flex";
    modalTitle.textContent = "Add Warden";
    form.reset();
  };

  // Open Edit Modal with prefilled data
  editBtns.forEach((btn) => {
    btn.onclick = function () {
      const row = btn.closest("tr");
      const cells = row.querySelectorAll("td");

      modal.style.display = "flex";
      modalTitle.textContent = "Edit Warden";

      // Fill the modal form with row data
      form.querySelectorAll("input")[0].value = cells[1].textContent.trim(); // Name
      form.querySelectorAll("input")[1].value = cells[2].textContent.trim(); // Email
      form.querySelectorAll("input")[2].value = cells[3].textContent.trim(); // Phone
      form.querySelectorAll("input")[3].value = cells[4].textContent.trim(); // Block
    };
  });

  // Close Modal
  closeBtn.onclick = function () {
    modal.style.display = "none";
  };

  // Close Modal on background click
  window.onclick = function (event) {
    if (event.target === modal) {
      modal.style.display = "none";
    }
  };

  // Delete Confirmation
  deleteBtns.forEach((btn) => {
    btn.addEventListener("click", function () {
      rowToDelete = this.closest("tr");
      confirmBox.style.display = "flex";
    });
  });

  confirmYes.addEventListener("click", () => {
    if (rowToDelete) rowToDelete.remove();
    confirmBox.style.display = "none";
  });

  confirmNo.addEventListener("click", () => {
    confirmBox.style.display = "none";
  });
});