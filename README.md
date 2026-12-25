# CareerMatch AI – AI-Powered Job Recommendation System

CareerMatch AI is a job recommendation and skill analysis system developed using Python, Django REST Framework, PostgreSQL, and Machine Learning techniques.

The application analyzes uploaded resumes, extracts technical skills, and recommends relevant jobs by comparing resume content with job descriptions and required skills.

## Features

### User Authentication
- User registration and login.
- JWT-based authentication.
- Access and refresh token management.
- User profile management.
- Password change functionality.
- Secure logout using token blacklisting.

### Resume Management
- Upload resumes in PDF format.
- Extract text from PDF resumes.
- Automatically identify technical skills.
- View uploaded resumes and extracted skills.
- Manage and delete personal resumes.

### Job Management
- Create, update, and delete job listings (admin only).
- Manage technical skills.
- Search jobs by title, company, and skills.
- Filter jobs by location, experience, and job type.
- Sort jobs by salary and creation date.

### AI-Powered Job Recommendations
- Analyze resume content using TF-IDF.
- Calculate text similarity using cosine similarity.
- Compare candidate skills with job requirements.
- Identify matched and missing skills.
- Calculate job matching scores.
- Rank jobs based on recommendation scores.

### Recommendation History
- View generated job recommendations.
- View recommendation details.
- Delete recommendation records.

### Frontend
- User registration and login pages.
- Interactive dashboard.
- Resume upload and management.
- Job search and filtering.
- Job recommendation results.
- Recommendation history.

## Machine Learning Approach

The recommendation engine uses content-based matching techniques.

**1. TF-IDF (Term Frequency–Inverse Document Frequency)**

Converts resume and job description text into numerical vectors.

**2. Cosine Similarity**

Measures the similarity between resume content and job descriptions.

**3. Skill Matching**

Compares extracted resume skills with the skills required by a job and identifies:

- Matched skills
- Missing skills
- Skill matching percentage

**4. Final Recommendation Score**

The final score combines text similarity and skill matching:

```python
final_score = (text_score * 0.4) + (skill_score * 0.6)
```

Jobs are ranked according to their final recommendation scores.

*Note: The recommendation score represents content similarity and skill matching, not the probability of getting hired.*

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend framework |
| Django REST Framework | API development |
| PostgreSQL | Database |
| Scikit-learn | Machine Learning techniques |
| Pandas | Data processing |
| NumPy | Numerical operations |
| PyMuPDF | PDF text extraction |
| Simple JWT | Authentication |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Postman | API testing |
| Git & GitHub | Version control |

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/accounts/register/` | Register user |
| POST | `/api/accounts/login/` | User login |
| POST | `/api/accounts/token/refresh/` | Refresh access token |
| POST | `/api/accounts/logout/` | User logout |
| GET | `/api/accounts/profile/` | Get user profile |
| PATCH | `/api/accounts/profile/` | Update user profile |
| POST | `/api/accounts/change-password/` | Change password |

### Resume Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/resumes/upload/` | Upload resume |
| GET | `/api/resumes/` | List resumes |
| GET | `/api/resumes/{id}/` | Resume details |
| DELETE | `/api/resumes/{id}/delete/` | Delete resume |

### Job Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/jobs/` | List jobs |
| POST | `/api/jobs/` | Create job |
| GET | `/api/skills/` | List skills |
| POST | `/api/skills/` | Create skill |

### Job Recommendations

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/recommendations/jobs/` | Generate recommendations |
| GET | `/api/recommendations/history/` | View recommendation history |
| GET | `/api/recommendations/history/{id}/` | View recommendation details |
| DELETE | `/api/recommendations/history/{id}/delete/` | Delete history record |

## Future Improvements

- Implement advanced NLP techniques for better resume analysis.
- Add OCR support for scanned PDF resumes.
- Improve skill extraction using NLP models.
- Add job application tracking.
- Deploy the application to a cloud platform.
- Improve recommendation accuracy using larger datasets.

## Author

**Jatin Chandel**

Python | Django | Django REST Framework | PostgreSQL | Machine Learning

GitHub: [jatinchandel58-jc](https://github.com/jatinchandel58-jc)
