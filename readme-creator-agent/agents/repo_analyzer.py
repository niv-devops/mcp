import os

def analyze_repo(path):
    file_summary = []
    for root, dirs, files in os.walk(path):
        for file in files:
            ext = os.path.splitext(file)[1]
            file_summary.append(ext)
    summary = {
        ".py": file_summary.count(".py"),
        ".js": file_summary.count(".js"),
        ".md": file_summary.count(".md"),
        ".json": file_summary.count(".json")
    }
    return summary
