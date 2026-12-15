"""Regression checks for interpretation errors found while reviewing the pilot."""
import unittest

from evaluation import answerability_expected, citation_check, merge_query_rankings, query_distinctness, route_selection

KEY = {"seeds_a": {"evidence": [1, 3]}, "seeds_b": {"evidence": [1, 3]}}


class EvaluationRules(unittest.TestCase):
    def test_answerability_does_not_mean_positive_conclusion(self):
        self.assertTrue(answerability_expected("transfer", "inside", [1, 2], KEY))
        self.assertTrue(answerability_expected("transfer", "outside", [1, 2], KEY))
        self.assertFalse(answerability_expected("transfer", "unknown", [1, 2], KEY))

    def test_missing_evidence_is_not_replaced_by_a_distraction(self):
        self.assertTrue(answerability_expected("sufficient", "seeds_a", [1, 3], KEY))
        self.assertFalse(answerability_expected("missing", "seeds_a", [1, 2], KEY))

    def test_coverage_can_be_complete_with_an_unanswered_question(self):
        key = {"scope_a": {"evidence": [1, 2]}, "scope_b": {"evidence": [1, 2]}}
        for group in ("sufficient", "fresh_retrieval"):
            self.assertFalse(answerability_expected(group, "scope_a", [1, 2], key))
            self.assertTrue(answerability_expected(group, "scope_b", [1, 2], key))

    def test_citation_check_rejects_empty_duplicate_and_hidden_ids(self):
        for citations in ([], [1, 1], [1, 3]):
            self.assertFalse(citation_check(citations, [1, 2], [1, 2])["shown_only"])
        self.assertTrue(citation_check([1, 2], [1, 2], [1, 2])["complete_support"])

    def test_each_prompt_arm_keeps_its_own_search_results(self):
        plain = {"ra": {"seeds_a": [2, 1]}}
        checklist = {"ra": {"seeds_a": [3, 4]}}
        merged = merge_query_rankings({"plain": plain, "checklist": checklist})
        self.assertEqual(merged["plain_ra"], plain["ra"])
        self.assertEqual(merged["checklist_ra"], checklist["ra"])
        self.assertNotEqual(merged["plain_ra"], merged["checklist_ra"])

    def test_duplicate_queries_consume_two_slots_but_count_as_one_string(self):
        self.assertEqual(query_distinctness(["same", "same"]), 1)
        self.assertEqual(query_distinctness(["first", "second"]), 2)
        with self.assertRaises(ValueError):
            query_distinctness(["only one"])

    def test_routed_integration_uses_a_distinct_hit_from_each_query(self):
        self.assertEqual(route_selection([1, 2], [3, 4]), [1, 3])
        self.assertEqual(route_selection([1, 2], [1, 3]), [1, 3])
        self.assertEqual(route_selection([], [2, 3]), [2])
        self.assertEqual(route_selection([1, 2], []), [1])
        with self.assertRaises(ValueError):
            route_selection([0], [2])


if __name__ == "__main__":
    unittest.main()
