// ================= API BASE =================
const API_BASE_URL = "http://127.0.0.1:5000";

// ================= ELEMENT =================
const schemesContainer = document.getElementById("schemesContainer");

// ================= LOAD SCHEMES =================
async function loadSchemes() {

    try {
        const response = await fetch(`${API_BASE_URL}/schemes`);
        const schemes = await response.json();

        displaySchemes(schemes);

    } catch (error) {
        console.log(error);
        alert("Failed to load schemes");
    }
}

// ================= DISPLAY SCHEMES =================
function displaySchemes(schemes) {

    schemesContainer.innerHTML = "";

    schemes.forEach((scheme) => {

        schemesContainer.innerHTML += `
            <div class="scheme-card">

                <h2>${scheme.name}</h2>

                <p>${scheme.description}</p>

                <a href="${scheme.website}" target="_blank">
                    Visit Website
                </a>

            </div>
        `;
    });
}

// ================= INIT =================
loadSchemes();