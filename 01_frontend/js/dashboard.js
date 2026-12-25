// Check whether the user is logged in
const accessToken = sessionStorage.getItem("access_token");

if (!accessToken) {
    window.location.href = "login.html";
}

const logoutBtn = document.getElementById("logoutBtn");

if (logoutBtn) {
    logoutBtn.addEventListener("click", async function () {

        const refreshToken = sessionStorage.getItem("refresh_token");
        const accessToken = sessionStorage.getItem("access_token");

        try {
            await fetch("http://127.0.0.1:8000/api/accounts/logout/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${accessToken}`
                },
                body: JSON.stringify({
                    refresh: refreshToken
                })
            });
        } catch (error) {
            console.log("Logout request failed:", error);
        }

        sessionStorage.removeItem("access_token");
        sessionStorage.removeItem("refresh_token");

        window.location.href = "login.html";
    });
}

async function loadResumeCount() {

    const accessToken = sessionStorage.getItem("access_token");

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/api/resumes/",
            {
                method: "GET",
                headers: {
                    "Authorization": `Bearer ${accessToken}`
                }
            }
        );

        if (!response.ok) {
            throw new Error("Unable to load resumes.");
        }

        const data = await response.json();

        // Handle DRF pagination
        const resumes = Array.isArray(data) ? data : data.results;

        document.getElementById("resumeCount").textContent =
            resumes.length;

    } catch (error) {
        console.error(error);
    }
}

loadResumeCount();
async function loadProfile() {

    const token = sessionStorage.getItem("access_token");

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/api/accounts/profile/",
            {
                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );

        if (!response.ok) {
            throw new Error("Unable to load profile.");
        }

        const data = await response.json();

        // Adjust this if your API uses a response wrapper.
        const profile = data.data || data;

        document.getElementById("userName").textContent =
            `${profile.first_name || ""} ${profile.last_name || ""}`;

        document.getElementById("userEmail").textContent =
            profile.email;

    } catch (error) {
        console.error(error);
    }
}

loadProfile();