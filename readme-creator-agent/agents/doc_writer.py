import os
from models.local_llm import call_llm

USE_DOCKER_LLM = os.getenv("USE_DOCKER_LLM", "false").lower() == "true"

if USE_DOCKER_LLM:
    from models.docker_llm import call_llm
else:
    from models.local_llm import call_llm

def generate_readme(repo_summary, repo_url):
    prompt = f"""
You are an AI that writes professional README.md files.

Repository Summary: {repo_summary}
Repository URL: {repo_url}

Write a complete README.md with:
- Title
- Description
- Setup
- Usage
- Features
- License (if applicable)

Use Markdown formatting.
"""
    return call_llm(prompt)
