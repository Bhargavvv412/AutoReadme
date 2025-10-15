import os
import requests
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def fetch_repo_structure(repo_url):
    """Extract repo owner and name, then fetch GitHub repo tree"""
    try:
        parts = repo_url.rstrip('/').split('/')
        owner, repo = parts[-2], parts[-1]
        api_url = f"https://api.github.com/repos/{owner}/{repo}/contents"
        response = requests.get(api_url)
        response.raise_for_status()
        return response.json(), owner, repo
    except Exception as e:
        print(f"❌ Error fetching repo: {e}")
        return None, None, None

def read_file_content(file_url):
    """Fetch file content from GitHub (if text)"""
    try:
        raw_url = file_url.replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/")
        return requests.get(raw_url).text
    except:
        return ""

def extract_main_files(files):
    """Heuristically find main logic files"""
    main_keywords = ["main", "app", "api", "agent", "dashboard"]
    important_files = []
    for f in files:
        name = f.get("name", "").lower()
        if any(key in name for key in main_keywords) and name.endswith(".py"):
            important_files.append(f["download_url"])
    return important_files

def summarize_code(code_snippet, filename):
    """Ask Gemini to summarize code purpose"""
    prompt = f"""
    You are an expert AI software engineer. Summarize what this Python file does.
    Filename: {filename}
    Code:
    {code_snippet[:4000]}  # limit for Gemini
    """
    model = genai.GenerativeModel("gemini-2.5-flash")
    return model.generate_content(prompt).text

def generate_readme(repo_name, summaries):
    """Generate final README using Gemini"""
    joined_summary = "\n\n".join(summaries)
    prompt = f"""
    You are a professional README generator AI.
    Generate a complete, detailed, stylish README.md file for the project: **{repo_name}**
    Use the following summaries of the codebase to explain its functionality.
    {joined_summary}

    Include:
    - Overview
    - Features
    - Installation steps
    - Usage (commands or examples)
    - File Descriptions
    - Author Info
    Make it clean, well-structured, and human-readable.
    """
    model = genai.GenerativeModel("gemini-1.5-flash")
    return model.generate_content(prompt).text

def main():
    repo_url = input("Enter GitHub Repo URL: ").strip()
    files, owner, repo_name = fetch_repo_structure(repo_url)
    if not files:
        print("Could not fetch repo data.")
        return

    # Get main code files
    important_files = extract_main_files(files)
    summaries = []

    for file_url in important_files:
        code = read_file_content(file_url)
        summary = summarize_code(code, file_url.split('/')[-1])
        summaries.append(summary)
        print(f"✅ Summarized {file_url.split('/')[-1]}")

    readme_content = generate_readme(repo_name, summaries)

    with open("README_GENERATED.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("\n🎉 README_GENERATED.md created successfully!")

if __name__ == "__main__":
    main()
