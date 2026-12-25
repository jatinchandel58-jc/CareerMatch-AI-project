
const RESUME_API = "http://127.0.0.1:8000/api/resumes/";

const token = sessionStorage.getItem("access_token");

// Upload Resume
const resumeForm = document.getElementById("resumeForm");

resumeForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const title = document.getElementById("resumeTitle").value;
    const file = document.getElementById("resumeFile").files[0];

    const message = document.getElementById("uploadMessage");

    if (!file) {
        message.textContent = "Please select a PDF file.";
        return;
    }

    if (file.type !== "application/pdf") {
        message.textContent = "Only PDF files are allowed.";
        return;
    }

    const formData = new FormData();

    formData.append("title", title);
    formData.append("file", file);

    try {
        const response = await fetch(RESUME_API + "upload/", {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${token}`
            },
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(JSON.stringify(data));
        }

        message.textContent = "Resume uploaded successfully!";
        message.style.color = "green";

        resumeForm.reset();

        loadResumes();

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
});


// Load Uploaded Resumes
async function loadResumes() {

    const resumeList = document.getElementById("resumeList");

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

        const resumes = Array.isArray(data) ? data : data.results;

        resumeList.innerHTML = "";

        if (!resumes || resumes.length === 0) {
            resumeList.textContent = "No resumes uploaded yet.";
            return;
        }

        resumes.forEach(function (resume) {

            const item = document.createElement("div");
            item.className = "resume-item";

            const title = document.createElement("h3");
            title.textContent = resume.title;

            const date = document.createElement("p");
            date.textContent = "Uploaded: " +
                new Date(resume.uploaded_at).toLocaleDateString();

            const skillsHeading = document.createElement("h4");
            skillsHeading.textContent = "Extracted Skills:";

            const skillsContainer = document.createElement("div");

            (resume.skills || []).forEach(function (skill) {
                const tag = document.createElement("span");
                tag.className = "skill-tag";
                tag.textContent = skill.name;
                skillsContainer.appendChild(tag);
            });

            item.appendChild(title);
            item.appendChild(date);
            item.appendChild(skillsHeading);
            item.appendChild(skillsContainer);

            resumeList.appendChild(item);
        });

    } catch (error) {
        resumeList.textContent = error.message;
    }
}

loadResumes();
