# Read by repo.mk. What to do when this folder goes: README.md beside it.
##@ The old window (ui/): hcode_ui
.PHONY: ui ui-run ui-test install-ui
ui: libs ## The window, in target/hcode_ui
	@mkdir -p target
	@$(BLOOD_LIB)/scripts/build_window.py code_ui.main target/hcode_ui.new && mv -f target/hcode_ui.new target/hcode_ui

# The build farm makes `release` and then this one, and takes the programs that stand in target/.
.PHONY: app
app: ui

install-ui: ui ## Build the window and put it in ~/hero/bin, as hcode_ui
	@mkdir -p $(BIN) && cp target/hcode_ui $(BIN)/hcode_ui.new && mv -f $(BIN)/hcode_ui.new $(BIN)/hcode_ui

# `make install` puts both programs there: the recipe in the Makefile puts hcode, this one hcode_ui.
install: install-ui

ui-run: ui ## Build it and open it. The server must run: make run
	@target/hcode_ui

ui-test: ui ## The main work in the window, on the real server, off the screen. PICTURES=<folder> keeps what it saw
	@$(MAKE) --no-print-directory -C $(BLOOD_LIB) build-mcp
	@ui/test/window_test.py target/hcode_ui $(PICTURES)

