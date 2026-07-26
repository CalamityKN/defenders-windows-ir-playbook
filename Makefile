.PHONY: validate build serve
validate:
	python scripts/validate_content.py
	python scripts/validate_sources.py
	python scripts/validate_attack_mappings.py
build: validate
	mkdocs build --strict
serve:
	mkdocs serve

