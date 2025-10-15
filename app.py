import os
import requests
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# 🔑 Load environment variables
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# 🔧 Configure Gemini
genai.configure(api_key=GOOGLE_API_KEY)

# --- Helper functions ---
def extract_repo_details(url):
    """Extract username and repo name from GitHub link."""
    parts = url.strip("/").split("/")
    return parts[-2], parts[-1]

def get_repo_files(owner, repo, path=""):
    """Recursively fetch files and folders from a GitHub repo."""
    api_url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"} if GITHUB_TOKEN else {}
    response = requests.get(api_url, headers=headers)
    response.raise_for_status()
    items = response.json()

    files = []
    for item in items:
        if item["type"] == "file" and item["name"].endswith((".py", ".js", ".java", ".cpp", ".ipynb")):
            files.append(item["download_url"])
        elif item["type"] == "dir":
            files.extend(get_repo_files(owner, repo, item["path"]))
    return files

def get_file_content(file_url):
    """Download raw code from GitHub."""
    response = requests.get(file_url)
    return response.text

def summarize_with_gemini(prompt):
    """Generate summary or README with Gemini."""
    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt)
    return response.text

def generate_readme(repo_url):
    owner, repo = extract_repo_details(repo_url)
    files = get_repo_files(owner, repo)

    summaries = []
    for file_url in files[:5]:  # limit to 5 files
        file_name = file_url.split("/")[-1]
        code = get_file_content(file_url)
        prompt = f"""
        You are an expert developer. Summarize what '{file_name}' does in 3-5 bullet points and describe its role in the project.
        Code:
        {code[:4000]}
        """
        summary = summarize_with_gemini(prompt)
        summaries.append(f"### {file_name}\n{summary}\n")

    final_prompt = f"""
    You are a professional technical writer.
    Using these file summaries, create a detailed and polished README.md for the GitHub repo {repo_url}.
    Include sections like:
    - Title
    - Overview
    - Features
    - Installation
    - Usage
    - File Descriptions
    - Author Info

    Summaries:
    {''.join(summaries)}
    """
    return summarize_with_gemini(final_prompt)

# --- Streamlit UI ---
st.set_page_config(page_title="AutoReadme AI", page_icon="🤖", layout="centered")

st.title("🤖 AutoReadme Generator")
st.write("Automatically generate a detailed **README.md** from any public GitHub repo using Google Gemini!")

repo_url = st.text_input("🔗 Enter GitHub Repository URL", placeholder="https://github.com/username/repo")

if st.button("✨ Generate README"):
    if not repo_url:
        st.warning("Please enter a valid GitHub repository URL.")
    else:
        with st.spinner("Scanning repository and generating README... ⏳"):
            try:
                readme = generate_readme(repo_url)
                st.success("✅ README generated successfully!")
                st.download_button("📥 Download README.md", readme, file_name="README_GENERATED.md")
                st.markdown("### 📝 Preview:")
                st.code(readme, language="markdown")
            except Exception as e:
                st.error(f"❌ Error: {e}")
