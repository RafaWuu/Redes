# Directories
SCRIPTS_DIR = ./scripts
SRC_DIR = ./src

# SEND/LISTEN
PORT = 80
HOST = 10.0.0.1
TYPE = tcp
MSG  = ping
SENDER_PORT = 

# CHAIN
SIZE = 5

firewall:
	@echo "setting up firewall"
	@chmod +x $(SCRIPTS_DIR)/firewall.sh
	@sh $(SCRIPTS_DIR)/firewall.sh

controller:
	@echo "setting up controller"
	@chmod +x $(SCRIPTS_DIR)/controller.sh
	@sh $(SCRIPTS_DIR)/controller.sh

chain:
	@echo "building chain of $(SIZE) switches."
	@sudo python3 $(SRC_DIR)/chain.py $(SIZE)

send:
	@echo "sending $(MSG) as $(TYPE) to $(HOST):$(PORT)"
	@chmod +x $(SCRIPTS_DIR)/send.sh
	@if [ -z "$(SENDER_PORT)" ]; then \
		sh $(SCRIPTS_DIR)/send.sh $(TYPE) $(HOST) $(PORT); \
	else \
		sh $(SCRIPTS_DIR)/send.sh $(TYPE) $(HOST) $(PORT) $(SENDER_PORT); \
	fi

listen:
	@echo "listening as $(TYPE) at port:$(PORT)"
	@chmod +x $(SCRIPTS_DIR)/listen.sh
	@sh $(SCRIPTS_DIR)/listen.sh $(TYPE) $(PORT)

help:
	@echo "Posible commands"
	@echo "make firewall"
	@echo "make controller"
	@echo "make chain SIZE=n"
	@echo "make send TYPE=tcp/udp HOST=ip_host PORT=port_host"
	@echo "make listen TYPE=tcp/udp PORT=n"
	@echo "make help"
