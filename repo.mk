# blood_code: the contract is that of hero_code, the service has a name of its own
# The program is hcode: the server and the command line, from bin/. Its screens are a happ, in hnav.
# The service keeps the name blood_code: hcode --server runs it.
NAME     = hcode
CONTRACT = hero_code

##@ blood_code
.PHONY: contract
contract: ## Copy the contract again from ../hero_code, the shared `vfs` from ../hero_lib_osis, and the calls of Foundry from ../blood_foundry. `git` and `builds` are ours and stay, slides go out. Commit it by itself
	@rsync -a --delete --exclude=/oschemas/git --exclude=/oschemas/builds --exclude=/oschemas/vfs --exclude=/happs --exclude=/happs2 ../hero_code/services/hero_code/ services/hero_code/
	@rsync -a --delete ../hero_lib_osis/services/vfs/oschemas/vfs/ services/hero_code/oschemas/vfs/
	@scripts/no_slides.py
	@scripts/foundry_api.py
	@git status --short services

.PHONY: clients
clients: ## Make the calls to the build master and to hero_router again, from ../blood_buildmaster and ../hero_router. Needed when its schemas change: the id of a method comes from their shape
	@$(BLOOD_LIB)/scripts/calls.py lib/build_master/api.blood build_master blood_buildmaster/services/blood_buildmaster/oschemas blood_buildmaster build:build_search,build_get,build_log_read,build_start,build_cancel,queue_state releases:branches_state builders:builders_state
	@$(BLOOD_LIB)/scripts/calls.py lib/router_calls/api.blood router_calls hero_router/services/hero_router/oschemas hero_router aimodels:ai_chat secrets:secret_get_by_key

##@ The screens: the happ services/hero_code/happs2/code, shown by hnav of blood_navigator
HAPP = services/hero_code/happs2/code
.PHONY: happ happ-check happ-test
happ: ## Open the happ of this checkout in hnav. The server must run: make run
	@$(BIN)/hnav --app $(HAPP)

happ-check: ## Is every screen of the happ right, without opening it
	@$(BIN)/hnav --check $(HAPP)

happ-test: happ-check ## The main work in the happ, on the real server, off the screen. PICTURES=<folder> keeps what it saw
	@$(MAKE) --no-print-directory -C $(BLOOD_LIB) build-mcp
	@integration_test/happ_test.py $(BIN)/hnav $(PICTURES)

# The old window hcode_ui, as long as ui/ is there. Without ui/ nothing of it is made or installed.
-include ui/ui.mk

##@ Documentation
HDOCS ?= $(BIN)/hdocs
.PHONY: docs-check docs-build
docs-check: ## Check manual chapter order and links
	@$(HDOCS) check docs/blood_code_manual

docs-build: ## Build the Blood Code Manual (PDF + ebook) in strict mode
	@$(HDOCS) build docs/blood_code_manual --strict
