.PHONY: validate zips test collisions clean

validate:
	python3 scripts/validate_skills.py

test:
	python3 scripts/selftest.py
	python3 -m unittest discover -s tests -v

collisions:
	python3 scripts/check_collisions.py

zips:
	rm -rf dist && mkdir -p dist
	cd skills && for d in */; do n=$${d%/}; (cd $$n && zip -qr ../../dist/$$n.zip .); done
	@ls dist

clean:
	rm -rf dist
