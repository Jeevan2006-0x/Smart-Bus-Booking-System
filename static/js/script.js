document.addEventListener("DOMContentLoaded", () => {

    const password = document.getElementById("password");
    const togglePassword = document.getElementById("togglePassword");

    if (password && togglePassword) {

        togglePassword.addEventListener("click", () => {

            const icon = togglePassword.querySelector("i");

            if (password.type === "password") {
                password.type = "text";
                icon.classList.remove("fa-eye");
                icon.classList.add("fa-eye-slash");
            } else {
                password.type = "password";
                icon.classList.remove("fa-eye-slash");
                icon.classList.add("fa-eye");
            }

        });

    }

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(alert => {

        setTimeout(() => {

            alert.style.opacity = "0";
            alert.style.transform = "translateY(-10px)";

            setTimeout(() => {
                alert.remove();
            }, 500);

        }, 3000);

    });

    const deleteButtons = document.querySelectorAll(".delete-btn");

    deleteButtons.forEach(button => {

        button.addEventListener("click", event => {

            const confirmDelete = confirm("Are you sure you want to delete this record?");

            if (!confirmDelete) {
                event.preventDefault();
            }

        });

    });

    const phoneInput = document.querySelector("input[name='phone']");

    if (phoneInput) {

        phoneInput.addEventListener("input", () => {

            phoneInput.value = phoneInput.value.replace(/\D/g, "");

            if (phoneInput.value.length > 10) {
                phoneInput.value = phoneInput.value.slice(0, 10);
            }

        });

    }

    const ageInput = document.querySelector("input[name='age']");

    if (ageInput) {

        ageInput.addEventListener("input", () => {

            if (ageInput.value < 1) {
                ageInput.value = "";
            }

            if (ageInput.value > 120) {
                ageInput.value = 120;
            }

        });

    }

    const seatInput = document.querySelector("input[name='seats_required']");

    if (seatInput) {

        seatInput.addEventListener("input", () => {

            const maxSeats = Number(seatInput.max);

            if (Number(seatInput.value) > maxSeats) {
                seatInput.value = maxSeats;
            }

            if (Number(seatInput.value) < 1) {
                seatInput.value = 1;
            }

        });

    }

    const forms = document.querySelectorAll("form");

    forms.forEach(form => {

        form.addEventListener("submit", event => {

            let valid = true;

            form.querySelectorAll("[required]").forEach(field => {

                if (field.value.trim() === "") {

                    valid = false;
                    field.style.borderColor = "#dc3545";

                } else {

                    field.style.borderColor = "#d9d9d9";

                }

            });

            if (!valid) {

                event.preventDefault();
                alert("Please fill all required fields.");

            }

        });

    });

    document.querySelectorAll(".card").forEach((card, index) => {

        card.style.opacity = "0";
        card.style.transform = "translateY(20px)";

        setTimeout(() => {

            card.style.transition = "0.5s";
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";

        }, index * 150);

    });

});