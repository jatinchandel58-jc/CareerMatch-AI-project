
const RESUME_API = "http://127.0.0.1:8000/api/resumes/";
const RECOMMENDATION_API =
    "http://127.0.0.1:8000/api/recommendations/jobs/";

const token = sessionStorage.getItem("access_token");

const resumeSelect = document.getElementById("resumeSelect");
const recommendBtn = document.getElementById("recommendBtn");
const recommendationList =
    document.getElementById("recommendationList");

const recommendMessage =
    document.getElementById("recommendMessage");


// Load user's resumes
async function loadResumes() {

    try {

        const response = await fetch(RESUME_API, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (!response.ok) {
            throw new Error("Unable to load resumes.");
        }

        const data = await response.json();

        const resumes = Array.isArray(data)
            ? data
            : data.results;

        resumeSelect.innerHTML =
            '<option value="">Select Resume</option>';

        resumes.forEach(function (resume) {

            const option = document.createElement("option");

            option.value = resume.id;
            option.textContent = resume.title;

            resumeSelect.appendChild(option);

        });

    } catch (error) {

        resumeSelect.innerHTML =
            '<option value="">Failed to load resumes</option>';

        console.error(error);

    }
}


// Generate recommendations
recommendBtn.addEventListener("click", async function () {

    const resumeId = resumeSelect.value;

    if (!resumeId) {
        recommendMessage.textContent =
            "Please select a resume first.";
        recommendMessage.style.color = "red";
        return;
    }

    recommendMessage.textContent =
        "Analyzing your resume...";

    recommendationList.textContent =
        "Generating recommendations...";

    recommendBtn.disabled = true;

    try {

        const response = await fetch(RECOMMENDATION_API, {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },

            body: JSON.stringify({
                resume_id: resumeId
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.message || data.detail ||
                JSON.stringify(data)
            );
        }

        recommendMessage.textContent =
            "Recommendations generated successfully!";

        recommendMessage.style.color = "green";

        displayRecommendations(data.data);

    } catch (error) {

        recommendMessage.textContent = error.message;
        recommendMessage.style.color = "red";

        recommendationList.textContent =
            "Unable to generate recommendations.";

    } finally {

        recommendBtn.disabled = false;

    }

});


// Display recommendations
function displayRecommendations(jobs) {

    recommendationList.innerHTML = "";

    if (!jobs || jobs.length === 0) {

        recommendationList.textContent =
            "No matching jobs found. Try improving your resume skills.";

        return;
    }

    jobs.forEach(function (job) {

        const card = document.createElement("div");
        card.className = "recommendation-card";

        const title = document.createElement("h3");
        title.textContent = job.title;

        const company = document.createElement("p");
        company.textContent = "Company: " + job.company_name;

        const score = document.createElement("p");
        score.className = "score";
        score.textContent =
            job.similarity_score + "% Match";

        const matchedHeading = document.createElement("h4");
        matchedHeading.textContent = "Matched Skills";

        const matchedContainer = document.createElement("div");
        matchedContainer.className = "skill-section";

        job.matched_skills.forEach(function (skill) {

            const span = document.createElement("span");
            span.className = "matched-skill";
            span.textContent = skill;

            matchedContainer.appendChild(span);

        });

        const missingHeading = document.createElement("h4");
        missingHeading.textContent = "Missing Skills";

        const missingContainer = document.createElement("div");
        missingContainer.className = "skill-section";

        job.missing_skills.forEach(function (skill) {

            const span = document.createElement("span");
            span.className = "missing-skill";
            span.textContent = skill;

            missingContainer.appendChild(span);

        });

        card.appendChild(title);
        card.appendChild(company);
        card.appendChild(score);
        card.appendChild(matchedHeading);
        card.appendChild(matchedContainer);
        card.appendChild(missingHeading);
        card.appendChild(missingContainer);

        recommendationList.appendChild(card);

    });

}


// Load resumes when page opens
loadResumes();
