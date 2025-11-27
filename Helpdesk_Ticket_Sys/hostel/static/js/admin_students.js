// admin_students.js
// Provides modal open/close and small UX behaviours for admin_students.html
// Template expects global functions openAddForm() and closeAddForm()

document.addEventListener('DOMContentLoaded', () => {
  const modal = document.getElementById('addStudentModal') || document.querySelector('.modal');
  const saveBtn = modal ? modal.querySelector('.save-btn') : null;

  // openAddForm and closeAddForm are used in your template (inline onclick)
  window.openAddForm = function () {
    if (!modal) return;
    modal.classList.add('show');
    // focus first input
    const first = modal.querySelector('input[name="username"], input[type="text"], input[type="email"]');
    if (first) {
      first.focus();
    }
    // prevent background scroll
    document.body.style.overflow = 'hidden';
  };

  window.closeAddForm = function () {
    if (!modal) return;
    modal.classList.remove('show');
    document.body.style.overflow = '';
    const form = modal.querySelector('form');
    if (form) form.reset();
  };

  // close when clicking backdrop
  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) {
        window.closeAddForm();
      }
    });
  }

  // close on ESC
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      window.closeAddForm();
    }
  });

  // Confirm delete links (non-destructive: shows confirm then follows href)
  document.querySelectorAll('a.delete-btn').forEach(a => {
    a.addEventListener('click', (ev) => {
      const username = a.closest('tr')?.querySelector('td:nth-child(2)')?.innerText || 'this student';
      const ok = confirm(`Delete ${username}? This action cannot be undone.`);
      if (!ok) ev.preventDefault();
      // Note: if your delete endpoint expects POST, change template to use a form POST.
    });
  });

  // Small UX: disable save button after submit to prevent double clicks
  if (saveBtn) {
    const form = saveBtn.closest('form');
    if (form) {
      form.addEventListener('submit', () => {
        saveBtn.disabled = true;
        saveBtn.textContent = 'Saving…';
      });
    }
  }
});