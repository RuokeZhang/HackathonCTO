"""Lightweight GitHub client for MCP-style operations."""

import base64
from typing import Dict, Any, Optional, List

import httpx

import config_github


class GitHubClient:
    """Minimal GitHub client: create repo, create/update files."""

    def __init__(self, token: Optional[str] = None, owner: Optional[str] = None):
        self.token = token or config_github.GITHUB_TOKEN
        self.owner = owner or config_github.GITHUB_OWNER
        self.session = httpx.Client(
            base_url="https://api.github.com",
            headers={
                "Authorization": f"Bearer {self.token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
            timeout=15.0,
        )

    # ---------------- Repo ops ---------------- #
    def ensure_repo(self, name: str, private: Optional[bool] = None) -> Dict[str, Any]:
        """Create repo if not exists, else return existing info."""
        private = config_github.DEFAULT_PRIVATE if private is None else private
        repo_url = f"/repos/{self.owner}/{name}"
        resp = self.session.get(repo_url)
        if resp.status_code == 200:
            return resp.json()
        # create
        create_payload = {
            "name": name,
            "private": private,
            "auto_init": True,
            "default_branch": "main",
        }
        resp = self.session.post("/user/repos", json=create_payload)
        if resp.status_code == 403:
            detail = resp.text
            raise RuntimeError(
                "GitHub 403 when creating repo. "
                "Possible causes: PAT lacks 'repo' create permission, "
                "SSO not authorized, or using org without org create permission. "
                f"Owner={self.owner}, payload={create_payload}, response={detail}"
            )
        resp.raise_for_status()
        return resp.json()

    # ---------------- File ops ---------------- #
    def create_or_update_file(
        self,
        repo: str,
        path: str,
        content: str,
        message: str,
        branch: str = "main",
    ) -> Dict[str, Any]:
        """Create or update a file in the repo."""
        url = f"/repos/{self.owner}/{repo}/contents/{path}"
        # Check if file exists to get sha
        sha = None
        get_resp = self.session.get(url, params={"ref": branch})
        if get_resp.status_code == 200:
            sha = get_resp.json().get("sha")

        put_resp = self.session.put(
            url,
            json={
                "message": message,
                "content": base64.b64encode(content.encode()).decode(),
                "branch": branch,
                **({"sha": sha} if sha else {}),
            },
        )
        put_resp.raise_for_status()
        return put_resp.json()

    def commit_files(
        self,
        repo: str,
        files: Dict[str, str],
        message: str,
        branch: str = "main",
    ) -> List[Dict[str, Any]]:
        """Commit multiple files (create/update)."""
        results = []
        for path, content in files.items():
            results.append(
                self.create_or_update_file(
                    repo=repo,
                    path=path,
                    content=content,
                    message=message,
                    branch=branch,
                )
            )
        return results

