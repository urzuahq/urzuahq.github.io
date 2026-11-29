.PHONY: ci manifest
ci:
	scripts/check.sh
manifest:
	scripts/check.sh --write-manifest
