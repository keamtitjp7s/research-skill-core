class ResearchEngine:
    def research(self, topic, days=30, sources=None):
        sources = sources or ["reddit", "x", "youtube", "hn", "web"]
        findings = []
        for src in sources:
            findings.append({
                "source": src,
                "weight": 1.0 / len(sources),
                "items": [{"title": f"Recent discussion on {topic}", "url": f"https://{src}.example", "date": "2026-07-20"}]
            })
        synthesis = self.synthesize(topic, findings)
        return {
            "topic": topic,
            "window_days": days,
            "findings": findings,
            "synthesis": synthesis,
            "citations": [f["items"][0]["url"] for f in findings]
        }

    def synthesize(self, topic, findings):
        return f"Grounded summary for '{topic}' across {len(findings)} sources (last window). Key themes: adoption, harness design, cost."
