import gradio as gr
from agent import run_job_scout


def search_jobs(message, history):
    if not message.strip():
        return "Please enter a job search query."

    try:
        return run_job_scout(message)

    except Exception as e:
        return f"Something went wrong: {str(e)}"


demo = gr.ChatInterface(
    fn=search_jobs,
    title="🚀 JobScout – AI Job Search Assistant",
    description="Find relevant job opportunities using AI.",
    examples=[
        "Find Python jobs in Hyderabad for freshers",
        "Find Java jobs in Bangalore",
        "Find Generative AI jobs in Hyderabad",
        "Find Python full-time jobs in Hyderabad"
    ]
)

demo.launch()