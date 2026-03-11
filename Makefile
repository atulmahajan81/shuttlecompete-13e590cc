dev:
	@docker-compose up

test:
	@docker-compose exec api pytest --cov=backend tests/

migrate:
	@docker-compose exec api alembic upgrade head

deploy:
	@./scripts/deploy.sh