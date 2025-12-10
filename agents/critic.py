"""Critic Agent: LLM-based refinement to avoid over-engineering."""

import json
from typing import Dict, Any, List, Optional

from openai import OpenAI

import config


class CriticAgent:
    """Call OpenAI to refine scope, keep it relevant and small."""

    def __init__(self, client: Optional[OpenAI] = None) -> None:
        self.client = client or OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = "gpt-5.1"

    def _llm(self, idea: str, constraints: Dict[str, Any], scope: Dict[str, Any]) -> Dict[str, Any]:
        system_prompt = (
            "You are an expert hackathon planner. Return a JSON with up to "
            "5 must_have features, up to 5 optional features, up to 5 insights, "
            "and up to 5 warnings. Keep features tightly relevant to the idea. "
            "Prefer minimal scope; avoid merging unrelated project features."
        )

        candidate_features = scope.get("candidate_features", [])[:30]
        references = scope.get("references", [])[:10]

        user_payload = {
            "idea": idea,
            "constraints": constraints,
            "candidate_features": candidate_features,
            "references": references,
        }

        resp = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": (
                        "Given the following context, output JSON only:\n"
                        f"{json.dumps(user_payload, ensure_ascii=False)}\n\n"
                        "Response schema:\n"
                        "{\n"
                        '  \"must_have\": [\"...\"],\n'
                        '  \"optional\": [\"...\"],\n'
                        '  \"insights\": [\"...\"],\n'
                        '  \"warnings\": [\"...\"]\n'
                        "}"
                    ),
                },
            ],
            temperature=0.4,
        )

        content = resp.choices[0].message.content or "{}"
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return {}

    def critique(self, idea: str, scope: Dict[str, Any], constraints: Dict[str, Any]) -> Dict[str, Any]:
        result = self._llm(idea, constraints, scope)

        def normalize(key: str) -> List[str]:
            items = result.get(key, [])
            if not isinstance(items, list):
                return []
            # Deduplicate and trim length
            seen = set()
            out: List[str] = []
            for x in items:
                if not isinstance(x, str):
                    continue
                if x not in seen:
                    seen.add(x)
                    out.append(x.strip())
                if len(out) >= 5:
                    break
            return out

        must_have = normalize("must_have")
        optional = normalize("optional")
        insights = normalize("insights")
        warnings = normalize("warnings")

        # Fallback if LLM returned empty
        if not must_have and scope.get("candidate_features"):
            must_have = scope["candidate_features"][:3]
        if not warnings:
            warnings = ["Scope auto-generated; verify relevance to the idea."]

        return {
            "must_have": must_have,
            "optional": optional,
            "insights": insights,
            "warnings": warnings,
        }

