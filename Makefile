.PHONY: proto build up down logs pull-model

proto:
	$(MAKE) -C intent_service

build:
	docker compose build

up:
	docker compose up

down:
	docker compose down

logs:
	docker compose logs -f

pull-model:
	docker compose exec ollama ollama pull gpt-oss:20b
