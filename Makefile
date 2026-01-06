.PHONY: up down build test test-api test-web clean

up:
	docker-compose up -d

down:
	docker-compose down

build:
	docker-compose build

test: test-api test-web

test-api:
	docker-compose exec api pytest

test-web:
	docker-compose exec web npm test

clean:
	docker-compose down -v
	rm -rf apps/api/__pycache__
	rm -rf apps/web/node_modules
