import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class EngineeringExecutionProtocolTests(unittest.TestCase):
    def test_protocol_and_contract_are_linked_from_runtime(self):
        runtime = (ROOT / "You are TraceForge.md").read_text(encoding="utf-8")
        index = (ROOT / "methodology" / "README.md").read_text(encoding="utf-8")
        self.assertIn("TraceForge%20Engineering%20Execution%20Protocol.md", runtime)
        self.assertIn("TraceForge%20Engineering%20Execution%20Protocol.md", index)
        self.assertIn("Implementation%20Contract%20Template.md", runtime)
        self.assertIn("Implementation%20Contract%20Template.md", index)

    def test_protocol_defines_risk_profiles_and_design_gates(self):
        protocol = (
            ROOT / "methodology" / "TraceForge Engineering Execution Protocol.md"
        ).read_text(encoding="utf-8")
        for required in [
            "| **Critical** |",
            "| **High** |",
            "| **Normal** |",
            "Pre-Implementation Design Gate",
            "Implementation Self-Review",
            "Independent Review and Acceptance",
            "Financial and record-integrity work",
            "Security-sensitive work",
        ]:
            self.assertIn(required, protocol)

    def test_protocol_defines_explicit_acceptance_states(self):
        protocol = (
            ROOT / "methodology" / "TraceForge Engineering Execution Protocol.md"
        ).read_text(encoding="utf-8")
        for state in [
            "NOT STARTED",
            "DESIGN PENDING",
            "APPROVED",
            "IMPLEMENTING",
            "VERIFICATION PENDING",
            "REVIEW PENDING",
            "CHANGES REQUIRED",
            "ACCEPTED",
            "BLOCKED",
        ]:
            self.assertIn(f"**{state}**", protocol)

    def test_contract_maps_requirements_to_acceptance_and_verification(self):
        contract = (
            ROOT / "templates" / "Implementation Contract Template.md"
        ).read_text(encoding="utf-8")
        for required in [
            "Repository Starting Point",
            "Requirements and Acceptance Criteria",
            "Design / Preflight Gate",
            "Verification Plan",
            "Git and Authority Boundaries",
            "Final Handoff",
        ]:
            self.assertIn(required, contract)
        self.assertIn("| R-01 |", contract)
        self.assertIn("No implementation code may begin", contract)

    def test_review_checklist_covers_contract_and_sensitive_integrity(self):
        checklist = (
            ROOT / "templates" / "Engineering Review Checklist.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## Contract and Design", checklist)
        self.assertIn("## Financial and Security Integrity (when applicable)", checklist)
        self.assertIn("Concurrency claims", checklist)


if __name__ == "__main__":
    unittest.main()
