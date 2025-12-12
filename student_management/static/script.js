// Confirm before deleting a student
function confirmDelete(id) {
    return confirm("Are you sure you want to delete student ID: " + id + "?");
}

// Auto-hide message after 3 seconds (if any message exists)
document.addEventListener("DOMContentLoaded", function() {
    const msg = document.getElementById("message");
    if (msg) {
        setTimeout(() => {
            msg.style.display = "none";
        }, 3000);
    }
});
