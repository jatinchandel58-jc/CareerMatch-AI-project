
const HISTORY_API =
    "http://127.0.0.1:8000/api/recommendations/history/";

const token = sessionStorage.getItem("access_token");

const historyList = document.getElementById("historyList");


// Load recommendation history
async function loadHistory() {

    try {

        const response = await fetch(HISTORY_API, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (!response.ok) {
            throw new Error("Unable to load recommendation history.");
        }

        const data = await response.json();

        const history = Array.isArray(data)
            ? data
            : data.results;

        displayHistory(history);

    } catch (error) {

        historyList.textContent = error.message;

    }
}


// Display history
function displayHistory(history) {

    historyList.innerHTML = "";

    if (!history || history.length === 0) {
        historyList.textContent = "No recommendation history found.";
        return;
    }

    history.forEach(function (item) {

        const card = document.createElement("div");
        card.className = "history-card";

        const title = document.createElement("h3");
        title.textContent = item.job_title;

        const company = document.createElement("p");
        company.textContent = "Company: " + item.company_name;

        const score = document.createElement("p");
        score.className = "history-score";
        score.textContent = item.similarity_score + "% Match";

        const date = document.createElement("p");
        date.textContent = "Generated: " +
            new Date(item.created_at).toLocaleDateString();

        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "Delete";

        deleteBtn.addEventListener("click", function () {
            deleteHistory(item.id);
        });

        card.appendChild(title);
        card.appendChild(company);
        card.appendChild(score);
        card.appendChild(date);
        card.appendChild(deleteBtn);

        historyList.appendChild(card);

    });
}


// Delete history record
async function deleteHistory(id) {

    const confirmDelete = confirm(
        "Are you sure you want to delete this recommendation?"
    );

    if (!confirmDelete) {
        return;
    }

    try {

        const response = await fetch(HISTORY_API + id + "/delete/", {

            method: "DELETE",

            headers: {
                "Authorization": `Bearer ${token}`
            }

        });

        if (!response.ok) {
            throw new Error("Unable to delete recommendation.");
        }

        alert("Recommendation deleted successfully.");

        loadHistory();

    } catch (error) {

        alert(error.message);

    }
}


// Load history when page opens
loadHistory();
