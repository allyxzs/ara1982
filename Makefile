.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1982 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1982 demo
grafico:
	./bin/ara1982 grafico assets/grafico.svg
serve:
	./bin/ara1982 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1982 grafico /tmp/ara1982-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1982-grafico-check.svg
	./bin/ara1982 demo > /dev/null
	./bin/ara1982 umami exemplo/umami.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
