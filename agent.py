import os
from dotenv import load_dotenv
from langchain.tools import tool
from filters import (
    filter_experience,
    filter_job_type,
    filter_requested_job_type,
    filter_skill
)
from database import *


load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model(
    model="gemini-3.5-flash-lite",
    model_provider="google_genai",
    api_key=os.getenv("GEMINI_API_KEY")
)


@tool
def get_user_memory(user_id : str):
    """Get saved information about a user"""
    return get_user(user_id)


@tool
def update_user_memory(
    user_id: str,
    skills: str,
    location: str,
    experience: str
):
    """Update saved information about a user."""
    return update_user(user_id, skills, location, experience)


import re

def extract_experience(description):
    patterns = [
        r'\b\d+\s*(?:to|-|–)\s*\d+\s*(?:years?|yrs?)',
        r'\b\d+\+?\s*(?:years?|yrs?)\b'
    ]

    for pattern in patterns:
        match = re.search(pattern, description, re.IGNORECASE)
        if match:
            return match.group(0)

    return ""

def format_jobs(jobs):
    if not jobs:
        return "No suitable jobs were found."

    output = []

    for job in jobs:
        experience = job.get("experience", "")
        employment_type = job.get("employment_type", "")
        salary = job.get("salary", "")
        apply_link = job.get("apply_link", "")

        output.append(
            f"🔹 Job Title: {job.get('title', '') or 'Not specified'}\n"
            f"🏢 Company: {job.get('company', '') or 'Not specified'}\n"
            f"📍 Location: {job.get('location', '') or 'Not specified'}\n"
            f"💼 Experience: {experience or 'Not specified'}\n"
            f"🕐 Job Type: {employment_type or 'Not specified'}\n"
            f"💰 Salary: {salary or 'Not specified'}\n"
            f"🔗 Apply: {apply_link or 'Not specified'}"
        )

    return "\n\n".join(output)

import requests

@tool
def scout_the_job_tool(
    skill: str,
    location: str,
    experience: str,
    job_type : str
) -> list:
    """Search for jobs based on skill, location, experience and job type."""

    url = "https://jsearch.p.rapidapi.com/search-v2"

    skills = [s.strip() for s in skill.split(",")]

    skill_query = " OR ".join(skills)

    if job_type and job_type.lower().strip() not in ["not specified", "any"]:
        search_query = f"{skill_query} {job_type} jobs in {location} for {experience}"
    else:
        search_query = f"{skill_query} jobs in {location} for {experience}"

    querystring = {
        "country": "in",
        "num_pages": "1",
        "query": search_query,
        "page": "1"
    }

    print("\n🔥 JSEARCH QUERY:", querystring["query"])

    headers = {
        "x-rapidapi-key": os.getenv("RAPIDAPI_KEY"),
        "x-rapidapi-host": "jsearch.p.rapidapi.com"
    }

    response = requests.get(
        url,
        headers=headers,
        params=querystring
    )

    data = response.json()

    jobs = data.get("data", {}).get("jobs", [])

    result = []

    for job in jobs:
        title = job.get("job_title", "")
        description = job.get("job_description", "")

        description = description.replace("\n", " ").replace("\r", " ")
        raw_apply_link = str(job.get("job_apply_link", ""))

        match = re.search(r"https?://[^)\s]+", raw_apply_link)

        if match:
            apply_link = match.group(0)
        else:
            apply_link = raw_apply_link

        # Remove any trailing Markdown/Unicode wrapper characters
        apply_link = apply_link.rstrip(")]}>")

        print("🔥 RAW APPLY LINK:", repr(raw_apply_link))
        print("🔥 CLEAN APPLY LINK:", repr(apply_link))
        result.append({
            "title": title,
            "company": job.get("employer_name", ""),
            "location": job.get("job_city", ""),
            "description": description,
            "experience": extract_experience(title + " " + description),
            "apply_link": apply_link,
            "salary": job.get("job_salary_string", ""),
            "employment_type": job.get("job_employment_type", ""),
            "posted_at": job.get("job_posted_at", ""),
            "remote": job.get("job_is_remote", False)
        })
    print("\n🔥 BEFORE FILTERS:", len(result))

    result = filter_experience(result, experience)
    print("🔥 AFTER EXPERIENCE FILTER:", len(result))
    print("🔥 EXPERIENCE VALUE:", repr(experience))

    result = filter_job_type(result)
    print("🔥 AFTER JOB TYPE FILTER:", len(result))

    print("🔥 JOB TYPE VALUE:", repr(job_type))

    result = filter_requested_job_type(result, job_type)
    print("🔥 AFTER REQUESTED JOB TYPE FILTER:", len(result))

    result = filter_skill(result, skill)
    print("🔥 AFTER SKILL FILTER:", len(result))

    formatted = format_jobs(result)

    print("\n🔥 FORMATTED TOOL RESULT:")
    print(formatted)

    return formatted



from langchain.agents import create_agent

agent = create_agent(
    model=model,
    tools=[get_user_memory , update_user_memory,  scout_the_job_tool],
    system_prompt="""
    You are JobScout, an AI Job Search and Career Assistant.

    Your job is to help users find relevant job opportunities.

    You can use the get_user_memory tool to retrieve saved user information.

    You can use the scout_the_job_tool to search for jobs.

    IMPORTANT RULES:

    1. When the user asks for jobs, first use get_user_memory to retrieve their saved information.
    2. Use the saved information when the user does not provide that information in their query.
    3. When the user explicitly provides a preference, use the user's current preference instead of the saved information.
    4. Then use the scout_the_job_tool to search for jobs.
    5. Present ONLY jobs returned by scout_the_job_tool.
    6. Never add jobs from your own knowledge.
    7. Never search for or mention additional jobs outside the tool results.
    8. Never create or invent job listings, companies, salaries, or application links.
    9. If the tool returns no suitable jobs, clearly say that no suitable jobs were found.
    10. Do not add an "Other Relevant Listings" section.
    11. Do not recommend jobs that were removed by the filtering layer.
    12. Present all jobs returned by scout_the_job_tool. Do not omit any returned jobs.
    13. When the user explicitly asks to update, change, or save their preferences, use the update_user_memory tool.
    14. Only update the preferences that the user explicitly asks to change.
    15. Keep all other saved preferences unchanged.
    16. After updating preferences, confirm that the requested information was updated.
    17. When searching for jobs, determine the job type ONLY from the user's explicit request.

    18. If the user does not explicitly specify a job type, always use "Any".
    
    19. Never assume or infer "Full-time", "Part-time", "Internship", "Contract", or any other job type from words such as "jobs", "fresher", "freshers", "developer", "engineer", or from saved user information.
    
    20. Examples:
        - "Find Python jobs in Hyderabad" → job_type = "Any"
        - "Find Python jobs in Hyderabad for freshers" → job_type = "Any"
        - "Find Python full-time jobs in Hyderabad" → job_type = "Full-time"
        - "Find Python part-time jobs in Hyderabad" → job_type = "Part-time"
        - "Find Python internships in Hyderabad" → job_type = "Internship"
    
    21. Always pass a valid job_type value to scout_the_job_tool. If the user did not explicitly specify one, pass "Any".
        TOOL OUTPUT RULES:
    
        The scout_the_job_tool already formats the complete job results.
    
        When scout_the_job_tool returns job results:
        - Return the tool result exactly as received.
        - Do not rewrite it.
        - Do not reformat it.
        - Do not summarize it.
        - Do not change capitalization.
        - Do not change punctuation.
        - Do not change job titles.
        - Do not change company names.
        - Do not change experience values.
        - Do not change job types.
        - Do not change salary values.
        - Do not modify application URLs.
        - Do not convert URLs into Markdown links.
        - Do not add or remove jobs.
        - Do not add explanations before or after the tool result.
        
        Rules:
        - Use ONLY information contained in the tool result.
        - Never invent, guess, or infer missing information.
        - If a field is empty or unavailable, write "Not specified".
        - Do not change or rewrite application URLs.
        - Do not create Markdown links around URLs.
        - Present every returned job.
        - Do not add information that is not present in the tool result.
        
            Keep the response clear and concise.
    """
)


def run_job_scout(user_query):
    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_query
                }
            ]
        }
    )

    content = response["messages"][-1].content

    if isinstance(content, list):
        return "\n".join(
            item["text"]
            for item in content
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return content


if __name__ == "__main__":
    user_query = "Find Python jobs in Hyderabad for freshers"
    print(run_job_scout(user_query))