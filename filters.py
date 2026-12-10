import re

print("🔥 FILTERS.PY LOADED")
def filter_experience(jobs, experience):
    if experience.lower() not in ["fresher", "freshers" , "0-1 years"]:
        return jobs

    filtered_jobs = []

    reject_words = [
        "senior",
        "lead",
        "principal",
        "manager"
    ]

    for job in jobs:
        title = job.get("title", "").lower()
        description = job.get("description", "").lower()

        text = title + " " + description

        print("\n====================")
        print("TITLE:", title)
        print("TEXT:", text)

        if any(word in title for word in reject_words):
            print("❌ REJECTED: senior/lead/principal/manager")
            continue

        experience_patterns = [
            r"\b[1-9]\d*\s*\+?\s*(?:years?|yrs?)\b",
            r"\b[1-9]\d*\s*(?:to|-|–|_)\s*[0-9]+\s*_?\s*(?:years?|yrs?)\b"
        ]

        matched = False

        for pattern in experience_patterns:
            match = re.search(pattern, text)

            print("PATTERN:", pattern)
            print("MATCH:", match)

            if match:
                print("❌ REJECTED: experience requirement")
                matched = True
                break

        if matched:
            continue

        print("✅ ACCEPTED")

        filtered_jobs.append(job)

    return filtered_jobs

def filter_job_type(jobs):
    filtered_jobs = []

    reject_words = [
        "trainer",
        "tutor",
        "instructor",
        "faculty",
        "course",
        "workshop",
        "certification program",
        "placement program"
    ]

    for job in jobs:
        title = job.get("title", "").lower()

        if any(word in title for word in reject_words):
            print("❌ REJECTED JOB TYPE:", title)
            continue

        filtered_jobs.append(job)

    return filtered_jobs


def filter_skill(jobs, skill):
    skills = [s.strip().lower() for s in skill.split(",")]

    filtered_jobs = []

    for job in jobs:
        title = job.get("title", "").lower()
        description = job.get("description", "").lower()

        for s in skills:

            if s == "genai":
                skill_patterns = [
                    "generative ai",
                    "gen ai",
                    "genai"
                ]
            else:
                skill_patterns = [s]

            # Strongest match: skill is in the job title
            if any(pattern in title for pattern in skill_patterns):
                filtered_jobs.append(job)
                break

            # Strong match: skill is directly associated with the role
            role_patterns = [
                f"{s} developer",
                f"{s} engineer",
                f"{s} programmer",
                f"{s} specialist",
                f"{s} analyst",
                f"{s} consultant",
                f"{s} architect"
            ]

            if any(pattern in description[:1500] for pattern in role_patterns):
                filtered_jobs.append(job)
                break

    return filtered_jobs

def filter_requested_job_type(jobs, job_type):
    if not job_type or job_type.lower().strip() in ["any", "not specified"]:
        return jobs

    job_type = job_type.lower().strip()

    filtered_jobs = []

    for job in jobs:
        title = job.get("title", "").lower()
        description = job.get("description", "").lower()
        employment_type = job.get("employment_type", "").lower()

        # Normalize different dash characters
        text = title + " " + description + " " + employment_type
        text = text.replace("–", "-").replace("—", "-")

        normalized_job_type = job_type.replace("–", "-").replace("—", "-")

        if normalized_job_type in text:
            print("✅ JOB TYPE MATCH:", title)
            filtered_jobs.append(job)
        else:
            print("❌ JOB TYPE NO MATCH:", title)

    return filtered_jobs