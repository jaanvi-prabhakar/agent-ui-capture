.PHONY: setup run lint test ci

setup:
	python -m pip install -r requirements.txt
	python -m pip install -r requirements-dev.txt
	python -m playwright install

run:
	python -m agent.run --app linear --task "create project"

lint:
	pre-commit run --all-files

test:
	pytest -q

ci: lint test
