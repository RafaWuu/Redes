# Variables
TEST_SCRIPT = tests/run_tests.py
DEMO_SCRIPT = ./mininet/sim.sh
DEMO_MANUAL = ./mininet/sim_manual.sh
PROTOCOLS = snw tcp

.PHONY: all clean test demo demo-manual

# Default target
all: clean test demo demo-manual

# Clean up previous test results and storage
clean:
	@echo "Cleaning up storage..."
	python3 -c "import tests.storage_utils; tests.storage_utils.clean_storage('storage/server')"
	python3 -c "import tests.storage_utils; tests.storage_utils.clean_storage('storage/client')"

# Run tests for the specified protocols
test:
	@for protocol in $(PROTOCOLS); do \
		echo "Running tests with protocol $$protocol..."; \
		python3 $(TEST_SCRIPT) $$protocol; \
	done

# Run Mix Demo 3 clients 1 Server
demo:
	@echo "Running Mix Demo..."
	chmod +x $(DEMO_SCRIPT)
	$(DEMO_SCRIPT)

# Run Mix Demo 3 clients 1 Server (manual)
demo-manual:
	@echo "Running Mix Demo Manual..."
	chmod +x $(DEMO_MANUAL)
	$(DEMO_MANUAL)