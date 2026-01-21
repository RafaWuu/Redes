# Variables
SERVER_STORAGE = storage/server
CLIENT_STORAGE = storage/client
PORT = 12000
HOST = 10.0.0.1
PROTOCOL = snw
FILE = upload_snw
SRC = ../src

.PHONY = download upload server

all: download upload server

download:
	python3 $(SRC)/download.py -v -H $(HOST) -p $(PORT) -d $(CLIENT_STORAGE) -n $(FILE) -P $(PROTOCOL)

upload:
	python3 $(SRC)/upload.py -v -H $(HOST) -p $(PORT) -s $(CLIENT_STORAGE) -n $(FILE) -P $(PROTOCOL)

server:
	python3 $(SRC)/start-server.py -v -H $(HOST) -p $(PORT) -s $(SERVER_STORAGE) -P $(PROTOCOL)