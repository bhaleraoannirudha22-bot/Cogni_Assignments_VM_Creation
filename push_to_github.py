
import subprocess
import os

def push_to_github(repo_path, commit_message, branch_name="main"):
    """
    Adds, commits, and pushes changes to a GitHub repository.

    Args:
        repo_path (str): The absolute path to the local Git repository.
        commit_message (str): The commit message for the changes.
        branch_name (str): The name of the branch to push to (default is "main").
    """
    try:
        # Change current working directory to the repository path
        os.chdir(repo_path)
        print(f"Changed directory to: {os.getcwd()}")

        # 1. Add all changes
        print("Staging all changes...")
        add_command = ["git", "add", "."]
        subprocess.run(add_command, check=True, capture_output=True, text=True)
        print("Changes staged successfully.")

        # 2. Commit changes
        print(f"Committing changes with message: '{commit_message}'...")
        commit_command = ["git", "commit", "-m", commit_message]
        subprocess.run(commit_command, check=True, capture_output=True, text=True)
        print("Changes committed successfully.")

        # 3. Push to remote
        print(f"Pushing changes to branch '{branch_name}'...")
        push_command = ["git", "push", "origin", branch_name]
        subprocess.run(push_command, check=True, capture_output=True, text=True)
        print("Changes pushed to GitHub successfully.")

    except subprocess.CalledProcessError as e:
        print(f"Git command failed: {e}")
        print(f"Stdout: {e.stdout}")
        print(f"Stderr: {e.stderr}")
    except FileNotFoundError:
        print("Error: Git command not found. Make sure Git is installed and in your PATH.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        # Optionally change back to the original directory if needed
        # os.chdir(original_cwd)
        pass

if __name__ == "__main__":
    repository_path = "c:\\Users\\rashm\\OneDrive\\TerraAssignmentOne"
    
    if not os.path.isdir(os.path.join(repository_path, ".git")):
        print(f"Error: '{repository_path}' is not a valid Git repository.")
    else:
        push_to_github(
            repo_path=repository_path,
            commit_message="Initial commit",
            branch_name="main"
        )
