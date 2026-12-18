.PHONY: validate audit eval-agents distill health clean

validate:
	python3 System/scripts/validate_vault.py

audit:
	python3 System/scripts/measure_tokens.py

eval-agents:
	python3 Eval-Harness/evaluation/run_evals.py

distill:
	python3 System/scripts/distill_reflections.py

health:
	python3 System/scripts/brain_memory_mcp.py --cli health

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	rm -f Eval-Harness/evaluation/latest_trajectories.json
