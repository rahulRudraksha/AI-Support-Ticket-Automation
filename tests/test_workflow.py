import unittest
from unittest.mock import Mock

from src.schemas import (
    BillingAnalysis,
    ResolutionDecision,
    TicketTriage,
)
from src.workflow import process_ticket


class WorkflowTests(unittest.TestCase):
    def test_process_ticket_returns_a_complete_structured_result(self):
        triage_chain = Mock()
        triage_chain.invoke.return_value = TicketTriage(
            category="billing",
            priority="high",
            language="English",
        )

        router = Mock()
        router.invoke.return_value = BillingAnalysis(
            issue="Duplicate charge",
            amount="$50",
            transaction_count=2,
            refund_required=True,
        )

        resolution_chain = Mock()
        resolution_chain.invoke.return_value = ResolutionDecision(
            resolution_type="resolve",
            recommended_action="Issue a refund",
            requires_human=False,
            reason="The duplicate charge is confirmed",
        )

        response_chain = Mock()
        response_chain.invoke.return_value = "  We have issued your refund.  "

        workflow = {
            "triage_chain": triage_chain,
            "router": router,
            "resolution_chain": resolution_chain,
            "response_chain": response_chain,
        }
        ticket = {
            "ticket_id": "TKT-1",
            "customer_name": "Rahul",
            "ticket": "I was charged twice.",
        }

        result = process_ticket(ticket, workflow)

        self.assertEqual(result.ticket_id, "TKT-1")
        self.assertEqual(result.category, "billing")
        self.assertEqual(result.priority, "high")
        self.assertEqual(result.language, "English")
        self.assertEqual(result.resolution_type, "resolve")
        self.assertEqual(result.recommended_action, "Issue a refund")
        self.assertFalse(result.requires_human)
        self.assertEqual(result.response, "We have issued your refund.")
        self.assertIn("Duplicate charge", result.case_summary)

        triage_chain.invoke.assert_called_once_with(
            {
                "customer_name": "Rahul",
                "ticket": "I was charged twice.",
            }
        )
        router.invoke.assert_called_once_with(
            {
                "category": "billing",
                "customer_name": "Rahul",
                "ticket": "I was charged twice.",
            }
        )


if __name__ == "__main__":
    unittest.main()
