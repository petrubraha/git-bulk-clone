# Git Bulk Cone

This utility clones every public repository associated with a specific GitHub user or organization into a designated local directory.

## Core Functions

- **clone_org_repos(org_name)**: Fetches and clones repositories belonging to an organization.
- **clone_user_repos(user_name)**: Fetches and clones repositories belonging to a user.

## Execution

The script determines the target type via a boolean command-line argument and uses the `requests` library to interface with the GitHub API.

### Prerequisites

```bash
python -m venv .venv
pip install requests
```

### Run

```bash
python git_bulk_clone.py petrubraha
python git_bulk_clone.py petrubraha-classes is_org
python git_bulk_clone.py petrubraha-prototypes yes
```
