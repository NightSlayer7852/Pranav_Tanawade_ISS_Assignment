const form = document.getElementById("registrationForm");
const message = document.getElementById("message");

// display validation message
function showMessage(text, type) {
    message.textContent = text;
    message.className = type;
}

// handle form submission
form.addEventListener("submit", function (event) {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const phone = document.getElementById("phone").value.trim();
    const dob = document.getElementById("dob").value;
    const department = document.getElementById("department").value;
    const experience = document.getElementById("experience").value;
    const resume = document.getElementById("resume").files[0];
    const terms = document.getElementById("terms").checked;

    // name validation
    if (name.length < 3) {
        showMessage("Enter a valid name", "error");
        return;
    }

    // email validation
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailPattern.test(email)) {
        showMessage("Enter a valid email address", "error");
        return;
    }

    // password validation
    if (password.length < 8) {
        showMessage("Password must contain at least 8 characters", "error");
        return;
    }

    // phone number validation
    const phonePattern = /^[0-9]{10}$/;

    if (!phonePattern.test(phone)) {
        showMessage("Enter a valid 10 digit phone number", "error");
        return;
    }

    // date of birth validation
    if (!dob || new Date(dob) >= new Date()) {
        showMessage("Enter a valid date of birth", "error");
        return;
    }

    // gender validation
    const gender = document.querySelector('input[name="gender"]:checked');

    if (!gender) {
        showMessage("Select your gender", "error");
        return;
    }

    // department validation
    if (department === "") {
        showMessage("Select a department", "error");
        return;
    }

    // experience validation
    if (experience === "" || experience < 0 || experience > 40) {
        showMessage("Enter valid years of experience", "error");
        return;
    }

    // resume validation
    if (resume && !resume.name.toLowerCase().endsWith(".pdf")) {
        showMessage("Resume must be a PDF file", "error");
        return;
    }

    // terms validation
    if (!terms) {
        showMessage("Accept the terms and conditions", "error");
        return;
    }

    form.reset();

    showMessage(`Form validated successfully, ${name}!`, "success");
});

// clear message on form reset
form.addEventListener("reset", function () {
    message.textContent = "";
    message.className = "";
});