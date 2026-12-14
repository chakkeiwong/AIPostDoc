# Baxter-King P5 Pilot Corpus

This corpus supports the executable source-specific pilot in Audit-Replicate
Milestone 19 P5. The retained paper is NBER Working Paper 5022, the 1995
working-paper version of Baxter and King's 1999 article. The retained public
code comparator is the exact Statsmodels 0.14.6 implementation installed in
the active environment.

The pilot reconstructs the constrained finite Baxter-King filter operator for
quarterly periodicities 6-32 and truncation `K=12`. It does not replicate the
paper's empirical tables, establish a universally optimal `K`, or compare
filter superiority.

Primary hashes:

- paper PDF: `030e96c328c6d9ecff36a966db4bfec044a0b4f4fa05d8edfdbf447254d4cfba`
- Statsmodels 0.14.6 source: `39c9476316b43d499f4a240ab35f27b68bd1f221729ed060d9579a8f63a38c9b`

Plan: `docs/plans/audit_replicate_milestone19_reviewed_recipe_l3_closure_2026_07_17.md`
