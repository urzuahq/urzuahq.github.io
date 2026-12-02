.PHONY: ci manifest docs
ci:
	scripts/check.sh
manifest:
	scripts/check.sh --write-manifest
docs:
	python3 -I scripts/docs.py --write
