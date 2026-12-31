# blood_code: the contract is that of hero_code, the service has a name of its own
# The two programs: hcode (the server and the command line, from bin/) and hcode_ui (the window only, from ui/).
# The service keeps the name blood_code: hcode --server runs it.
NAME     = hcode
CONTRACT = hero_code

##@ blood_code
.PHONY: contract
contract: ## Copy the contract again from ../hero_code, the shared `vfs` from ../hero_lib_osis, and the calls of Foundry from ../blood_foundry. `git` is ours and stays, slides go out. Commit it by itself
	@rsync -a --delete --exclude=/oschemas/git --exclude=/oschemas/vfs --exclude=/happs2 ../hero_code/services/hero_code/ services/hero_code/
	@rsync -a --delete ../hero_lib_osis/services/vfs/oschemas/vfs/ services/hero_code/oschemas/vfs/
	@scripts/no_slides.py
	@scripts/foundry_api.py
	@git status --short services

##@ The window (ui/): hcode_ui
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

##@ Documentation
HDOCS ?= $(BIN)/hdocs
.PHONY: docs-check docs-build
docs-check: ## Check manual chapter order and links
	@$(HDOCS) check docs/blood_code_manual

docs-build: ## Build the Blood Code Manual (PDF + ebook) in strict mode
	@$(HDOCS) build docs/blood_code_manual --strict
