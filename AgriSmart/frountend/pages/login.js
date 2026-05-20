/* ================= REGISTER FORM ================= */
const API_BASE_URL = "http://127.0.0.1:5000";
const registerForm = document.getElementById("registerForm");

/* ================= REGISTER EVENT ================= */

registerForm.addEventListener("submit", async (e) => {

    e.preventDefault();

    /* ================= GET FORM DATA ================= */

    const farmerData = {

        name: document.getElementById("name").value,

        crop: document.getElementById("crop").value,

        quantity: document.getElementById("quantity").value,

        price: document.getElementById("price").value,

        phone: document.getElementById("phone").value,

        location: document.getElementById("location").value,

        email: document.getElementById("email").value,

        password: document.getElementById("password").value
    };

    try {

        /* ================= API REQUEST ================= */
const response = await fetch(`${API_BASE_URL}/register`, {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify(farmerData)
});

        const data = await response.json();

        /* ================= SUCCESS MESSAGE ================= */

        alert(data.message);

        /* ================= RESET FORM ================= */

        registerForm.reset();

    } catch (error) {

        console.log(error);

        alert("Registration Failed");

    }

});