// ================= API BASE =================
const API_BASE_URL = "http://127.0.0.1:5000";

// ================= ELEMENTS =================
const farmersContainer = document.getElementById("farmersContainer");
const searchInput = document.getElementById("searchInput");

// ================= DATA STORAGE =================
let allFarmers = [];

// ================= LOAD FARMERS =================
async function loadFarmers() {
    try {
        const response = await fetch(`${API_BASE_URL}/farmers`);
        const data = await response.json();

        allFarmers = data;
        displayFarmers(allFarmers);

    } catch (error) {
        console.log(error);
        alert("Failed to load farmers");
    }
}

// ================= DISPLAY FARMERS =================
function displayFarmers(farmers) {

    farmersContainer.innerHTML = "";

    if (!farmers || farmers.length === 0) {
        farmersContainer.innerHTML = "<h2>No Farmers Found</h2>";
        return;
    }

    farmers.forEach((farmer) => {

        farmersContainer.innerHTML += `
            <div class="card">
                <h2>${farmer.farmer_name || farmer.name}</h2>

                <p><strong>Crop:</strong> ${farmer.crop_name || farmer.crop}</p>

                <p><strong>Quantity:</strong> ${farmer.crop_quantity || farmer.quantity}</p>

                <p><strong>Price:</strong> ${farmer.crop_price || farmer.price}</p>

                <p><strong>Phone:</strong> ${farmer.farmer_phone || farmer.phone}</p>

                <p><strong>Location:</strong> ${farmer.farmer_location || farmer.location}</p>
            </div>
        `;
    });
}

// ================= SEARCH FUNCTION =================
searchInput.addEventListener("input", () => {

    const value = searchInput.value.toLowerCase();

    const filtered = allFarmers.filter((f) => {

        return (
            (f.farmer_name || f.name).toLowerCase().includes(value) ||
            (f.crop_name || f.crop).toLowerCase().includes(value)
        );

    });

    displayFarmers(filtered);
});

// ================= INIT =================
loadFarmers();