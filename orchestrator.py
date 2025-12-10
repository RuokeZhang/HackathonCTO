"""Simple orchestrator chaining retrieval, scope, and critic agents."""

from typing import Dict, Any, List

from agents.retrieval import RetrievalAgent
from agents.scope import ScopeAgent
from agents.critic import CriticAgent


class Orchestrator:
    """High-level pipeline to generate a hackathon plan."""

    def __init__(self) -> None:
        self.retrieval = RetrievalAgent()
        self.scope_agent = ScopeAgent()
        self.critic = CriticAgent()

    def plan(self, idea: str, constraints: Dict[str, Any]) -> Dict[str, Any]:
        # Step 1: retrieve overview chunks for similar projects
        overview_results = self.retrieval.retrieve(
            query=idea,
            top_k=5,
            chunk_type="overview",
        )

        # Step 2: retrieve feature chunks for scope suggestions
        feature_results = self.retrieval.retrieve(
            query=idea,
            top_k=5,
            chunk_type="features",
        )

        # Step 3: define scope from feature chunks
        scope = self.scope_agent.define_scope(
            user_request=idea,
            retrieved=feature_results,
        )

        # Step 4: critique the scope based on constraints
        critique = self.critic.critique(idea=idea, scope=scope, constraints=constraints)

        return {
            "idea": idea,
            "constraints": constraints,
            "similar_projects": overview_results,
            "scope": {
                "candidate_features": scope.get("candidate_features", []),
                "references": scope.get("references", []),
            },
            "critique": critique,
        }


def plan_project(idea: str, constraints: Dict[str, Any]) -> Dict[str, Any]:
    """Convenience function for direct use without instantiating the class."""
    return Orchestrator().plan(idea, constraints)

