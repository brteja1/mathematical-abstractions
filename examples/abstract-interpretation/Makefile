PYTHON ?= python3
.PHONY: check check-proof
check:
	$(PYTHON) -B -m unittest discover -s ../../tests -p test_abstract_interpretation.py -v
	$(PYTHON) -B evaluate.py

# Requires the repository's existing pinned Lean environment.
check-proof:
	$(PYTHON) -B compare_checkers.py $(PROOF_ARGS)
