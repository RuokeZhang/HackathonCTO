"""Scope Agent: gather candidate features from retrieved projects."""

from typing import List, Dict, Any


class ScopeAgent:
    """Collect candidate features from feature chunks."""

    def define_scope(
        self,
        user_request: str,
        retrieved: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        candidate_features = []
        references = set()

        for item in retrieved:
            meta = item.get("metadata", {})
            if meta.get("chunk_type") != "features":
                continue
            references.add(meta.get("project_name", ""))

            lines = item.get("document", "").splitlines()
            for line in lines:
                line = line.strip()
                if not line.startswith("-"):
                    continue
                cleaned = (
                    line.replace("[MUST]", "")
                    .replace("[OPTIONAL]", "")
                    .lstrip("- ")
                    .strip()
                )
                if cleaned:
                    candidate_features.append(cleaned)

        # Deduplicate while preserving order
        def dedup(items: List[str]) -> List[str]:
            seen = set()
            result = []
            for x in items:
                if x not in seen:
                    seen.add(x)
                    result.append(x)
            return result

        candidate_features = dedup(candidate_features)

        return {
            "request": user_request,
            "candidate_features": candidate_features,
            "references": [r for r in references if r],
            "notes": "Candidate features collected from retrieved feature chunks.",
        }

