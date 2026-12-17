
document.addEventListener("DOMContentLoaded", () => {
    // Automatically remove notification messages after 4 seconds.
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach((alert) => {
        setTimeout(() => {
            alert.style.transition = "opacity 0.5s ease";
            alert.style.opacity = "0";

            setTimeout(() => {
                alert.remove();
            }, 500);
        }, 4000);
    });

    // Confirm before deleting a student.
    const deleteForms = document.querySelectorAll(
        'form[action*="/delete/"]'
    );

    deleteForms.forEach((form) => {
        form.addEventListener("submit", (event) => {
            if (!confirm("Are you sure you want to delete this student?")) {
                event.preventDefault();
            }
        });
    });
});
