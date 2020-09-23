PROJECT_PATHS = ./app/ ./tests/
RUN = docker compose exec ltt
FRONT = npm --prefix app_frontend run

############ APP ###############
up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f ltt

# make migration M="describe the change"
migration:
	$(RUN) alembic revision --autogenerate -m "$(M)"

############ LINTING TOOLS ###############
format:
	$(RUN) black $(PROJECT_PATHS)
	$(RUN) isort $(PROJECT_PATHS)
	$(FRONT) format

lint:
	- $(RUN) flake8 $(PROJECT_PATHS)
	- $(RUN) black $(PROJECT_PATHS) --check
	- $(RUN) isort $(PROJECT_PATHS) --check-only
	- $(RUN) pylint ./app/
	- $(FRONT) lint
	- $(FRONT) format:check

############ TESTS ###############
test:
	$(RUN) pytest $(ARGS)
	$(FRONT) test

.PHONY: up down logs migration format lint test
