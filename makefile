ifneq (,$(wildcard ./.env))
	include .env
	export
endif

postgres-up:
	cd deploy/ && make postgres-up

docker-remove:
	-docker stop $$(docker ps -q)             
	-docker rm -f $$(docker ps -aq)           
	-docker rmi -f $$(docker images -q)
	-docker image prune -f

.PHONY: postgres-up docker-remove