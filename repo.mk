# blood_code: the contract is that of hero_code, the service has a name of its own
# The programs are hcode (the window) and hcode_server (the service, which keeps the name blood_code).
NAME     = hcode_server
CONTRACT = hero_code

##@ blood_code
.PHONY: contract
contract: ## Copy the contract again from ../hero_code, the shared `vfs` from ../hero_lib_osis, and the calls of Foundry from ../blood_foundry. `git` is ours and stays, slides go out. Commit it by itself
	@rsync -a --delete --exclude=/oschemas/git --exclude=/oschemas/vfs ../hero_code/services/hero_code/ services/hero_code/
	@rsync -a --delete ../hero_lib_osis/services/vfs/oschemas/vfs/ services/hero_code/oschemas/vfs/
	@scripts/no_slides.py
	@scripts/foundry_api.py
	@git status --short services

##@ The workbench in a window (desktop/)
.PHONY: app app-run app-test install-app
app: libs ## The window, in target/code_app
	@mkdir -p target
	@$(BLOOD) build code_app.main -o target/code_app.new && mv -f target/code_app.new target/code_app

install-app: app ## Build the window and put it in ~/hero/bin, as hcode
	@mkdir -p $(BIN) && cp target/code_app $(BIN)/hcode.new && mv -f $(BIN)/hcode.new $(BIN)/hcode

# `make install` puts both there: the recipe in the Makefile does hcode_server.
install: install-app

app-run: app ## Build it and open it. The server must run: make run
	@target/code_app

app-test: app ## The main work in the window, on the real server, off the screen. PICTURES=<folder> keeps what it saw
	@$(MAKE) --no-print-directory -C $(BLOOD_LIB) build-mcp
	@desktop/test/window_test.py target/code_app $(PICTURES)
