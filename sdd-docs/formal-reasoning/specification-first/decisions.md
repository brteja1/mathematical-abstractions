# Decisions

D1 / SF-1: Use content snapshots rather than timestamps. A starting snapshot retains unrelated work.
D2 / SF-2: Require whole-set consistency evidence before design and implementation. A complete status alone is insufficient.
D3 / SF-3: Reuse sdd_store.py for standalone gate commands. A full lifecycle ledger is unnecessary.
D4 / SF-4: Every skill entrypoint carries the same rule, including compatibility entrypoints.
D5: Gate metadata is a necessary bookkeeping exception. No other pre-specification document write is allowed.
The tool checks declared evidence and order at checkpoints. Honest specification classification and semantic review remain required.
