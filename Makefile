.PHONY: validate zips test clean

validate:
	python3 scripts/validate_skills.py

test:
	python3 skills/cost-model/scripts/cost_model.py skills/cost-model/assets/cost-inputs-example.json > /dev/null
	python3 scripts/selftest.py

zips:
	rm -rf dist && mkdir -p dist
	cd skills && for d in */; do n=$${d%/}; (cd $$n && zip -qr ../../dist/$$n.zip .); done
	@ls dist

clean:
	rm -rf dist
