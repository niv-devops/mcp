import shutil
import os
from utils.git_utils import clone_repo
from agents.repo_analyzer import analyze_repo
from agents.doc_writer import generate_readme

def main():
    repo_url = input("Enter GitHub repo URL: ")
    local_path = clone_repo(repo_url)
    summary = analyze_repo(local_path)
    print("[+] Repo analyzed:", summary)

    readme_content = generate_readme(summary, repo_url)
    with open("GENERATED_README.md", "w") as f:
        f.write(readme_content)
    print("[✓] README generated → GENERATED_README.md")

    if os.path.exists(local_path):
        shutil.rmtree(local_path)
        print(f"[🧹] Deleted temporary folder: {local_path}")

if __name__ == "__main__":
    main()
