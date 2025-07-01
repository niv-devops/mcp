import git
import os

def clone_repo(repo_url, dest_folder="cloned_repo"):
    if os.path.exists(dest_folder):
        return dest_folder
    git.Repo.clone_from(repo_url, dest_folder)
    return dest_folder
