import os
import requests
from crewai.tools import BaseTool


class PerplexitySearchTool(BaseTool):
    name: str = "Perplexity Search"
    description: str = (
        "Search the internet using Perplexity AI. Returns an AI-summarized "
        "answer with cited sources. Use this for researching markets, companies, "
        "trends, statistics, and any factual queries."
    )

    def _run(self, query: str) -> str:
        api_key = os.getenv("PERPLEXITY_API_KEY")
        if not api_key:
            return "Error: PERPLEXITY_API_KEY not set in environment variables."

        response = requests.post(
            "https://api.perplexity.ai/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "sonar",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a research assistant. Provide detailed, factual answers with sources.",
                    },
                    {"role": "user", "content": query},
                ],
            },
        )
        response.raise_for_status()
        data = response.json()

        answer = data["choices"][0]["message"]["content"]

        citations = data.get("citations", [])
        if citations:
            answer += "\n\nSources:\n"
            for i, url in enumerate(citations, 1):
                answer += f"[{i}] {url}\n"

        return answer
