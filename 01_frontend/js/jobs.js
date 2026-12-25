
const JOB_API = "http://127.0.0.1:8000/api/jobs/";

const jobList = document.getElementById("jobList");

// Load jobs
async function loadJobs() {

    const search = document.getElementById("searchInput").value;
    const location = document.getElementById("locationInput").value;
    const experience = document.getElementById("experienceFilter").value;
    const jobType = document.getElementById("jobTypeFilter").value;

    const params = new URLSearchParams();

    if (search) params.append("search", search);
    if (location) params.append("location", location);
    if (experience) params.append("experience", experience);
    if (jobType) params.append("job_type", jobType);

    jobList.textContent = "Loading jobs...";

    try {
        const response = await fetch(JOB_API + "?" + params.toString());

        if (!response.ok) {
            throw new Error("Unable to load jobs.");
        }

        const data = await response.json();

        const jobs = Array.isArray(data) ? data : data.results;

        displayJobs(jobs);

    } catch (error) {
        jobList.textContent = error.message;
    }
}


// Display jobs
function displayJobs(jobs) {

    jobList.innerHTML = "";

    if (!jobs || jobs.length === 0) {
        jobList.textContent = "No jobs found.";
        return;
    }

    jobs.forEach(function (job) {

        const card = document.createElement("div");
        card.className = "job-card";

        const title = document.createElement("h3");
        title.textContent = job.title;

        const company = document.createElement("p");
        company.textContent = "Company: " + job.company_name;

        const location = document.createElement("p");
        location.textContent = "Location: " + job.location;

        const experience = document.createElement("p");
        experience.textContent = "Experience: " + job.experience;

        const jobType = document.createElement("p");
        jobType.textContent = "Job Type: " + job.job_type;

        const skills = document.createElement("p");
        skills.textContent = "Required Skills: " +
            (job.skills || []).map(skill => skill.name).join(", ");

        card.appendChild(title);
        card.appendChild(company);
        card.appendChild(location);
        card.appendChild(experience);
        card.appendChild(jobType);
        card.appendChild(skills);

        jobList.appendChild(card);
    });
}


// Search button
document.getElementById("searchBtn").addEventListener("click", loadJobs);


// Load all jobs when page opens
loadJobs();
