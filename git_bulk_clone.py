import os
import sys
import subprocess
import requests

def _fetch_and_clone(api_url: str, entity_name: str) -> None:
    '''
    Internal helper to fetch repository data and clone them into a 
    directory named after the user or organization.
    '''
    if not os.path.exists(entity_name):
        os.makedirs(entity_name)

    try:
        response = requests.get(api_url)
        response.raise_for_status()
        repos = response.json()

        for repo in repos:
            repo_name = repo['name']
            clone_url = repo['clone_url']
            target_path = os.path.join(entity_name, repo_name)

            if not os.path.exists(target_path):
                print(f'Cloning {repo_name} into {entity_name}/...')
                subprocess.run(['git', 'clone', clone_url, target_path], check=True)
            else:
                print(f'Skipping {repo_name}; directory already exists.')
                
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data from GitHub API: {e}')
    except subprocess.CalledProcessError as e:
        print(f'Error during git clone: {e}')

def clone_org_repos(org_name: str) -> None:
    '''Fetches and clones all public repositories of a GitHub organization.'''
    url = f'https://api.github.com/orgs/{org_name}/repos'
    _fetch_and_clone(url, org_name)

def clone_user_repos(user_name: str) -> None:
    '''Fetches and clones all public repositories of a GitHub user.'''
    url = f'https://api.github.com/users/{user_name}/repos'
    _fetch_and_clone(url, user_name)

if __name__ == '__main__':
    try:
        target_name = sys.argv[1]
    except IndexError:
        print('Usage: python script.py <name> <is_organization_boolean>')
        sys.exit(1)

    try:
        is_org = sys.argv[2].lower() in ['true', '1', 't', 'y', 'yes', 'is_org']
    except IndexError:
        print('Defaulting: is_org = False')
        is_org = False

    if is_org:
        clone_org_repos(target_name)
    else:
        clone_user_repos(target_name)
