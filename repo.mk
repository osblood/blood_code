# blood_code: the contract is that of hero_code, the service has a name of its own
NAME     = blood_code
CONTRACT = hero_code

##@ blood_code
.PHONY: contract
contract: ## Copy the contract again from ../hero_code. `git` is ours and stays, slides go out. Commit it by itself
	@rsync -a --delete --exclude=/oschemas/git ../hero_code/services/hero_code/ services/hero_code/
	@scripts/no_slides.py
	@git status --short services

##@ The workbench in a window (desktop/)
.PHONY: app app-run app-test
app: libs ## The window, in target/code_app
	@mkdir -p target
	@$(BLOOD) build code_app.main -o target/code_app.new && mv -f target/code_app.new target/code_app

app-run: app ## Build it and open it. The server must run: make run
	@target/code_app

app-test: app ## The main work in the window, on the real server, off the screen. PICTURES=<folder> keeps what it saw
	@$(MAKE) --no-print-directory -C $(BLOOD_LIB) build-mcp
	@desktop/test/window_test.py target/code_app $(PICTURES)
