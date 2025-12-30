
"""
Research Assistant AI Application
Purpose:
Organize, summarize, and structure user-provided research material
without inventing facts, citations, interpretations, or claims.
"""

from typing import Dict, Optional

MANDATORY_SECTIONS = [
    "Structured Research Summary",
    "Key Gaps",
    "Methods",
    "Related Work",
    "APA References",
    "Future Directions",
]

class ResearchAssistantAI:
    def __init__(self):
        pass

    def _validate_input(self, user_input: Optional[str]) -> bool:
        if user_input is None:
            return False
        if not user_input.strip():
            return False
        return True

    def _insufficient_output(self) -> Dict[str, str]:
        return {
            section: "Insufficient information provided."
            for section in MANDATORY_SECTIONS
        }

    def process(self, user_material: Optional[str]) -> Dict[str, str]:
        if not self._validate_input(user_material):
            return self._insufficient_output()

        return {
            "Structured Research Summary": self._structured_summary(user_material),
            "Key Gaps": self._key_gaps(user_material),
            "Methods": self._methods(user_material),
            "Related Work": self._related_work(user_material),
            "APA References": self._apa_references(user_material),
            "Future Directions": self._future_directions(user_material),
        }

    def _structured_summary(self, text: str) -> str:
        return (
            "Summary based exclusively on the provided material. "
            "No additional interpretation or inference has been applied.\n\n"
            f"Source content excerpt:\n{text}"
        )

    def _key_gaps(self, text: str) -> str:
        return (
            "Only gaps explicitly mentioned in the provided material can be reported. "
            "If no gaps are stated, none are inferred."
        )

    def _methods(self, text: str) -> str:
        return (
            "Methods are reported only as described in the provided material. "
            "No methodological assumptions or reconstructions are introduced."
        )

    def _related_work(self, text: str) -> str:
        return (
            "Related work is limited to studies explicitly cited or described "
            "in the provided material."
        )

    def _apa_references(self, text: str) -> str:
        return (
            "APA references are listed only when full citation details "
            "are present in the provided material."
        )

    def _future_directions(self, text: str) -> str:
        return (
            "Future directions are reported only if explicitly stated "
            "in the provided material. No new directions are proposed."
        )


if __name__ == "__main__":
    assistant = ResearchAssistantAI()
    user_input = input("Paste research material and press Enter:\n")
    output = assistant.process(user_input)

    for section in MANDATORY_SECTIONS:
        print(section)
        print(output[section])
        print()
