.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1230 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1230 demo
grafico:
	./bin/ara1230 grafico assets/grafico.svg
serve:
	./bin/ara1230 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1230 grafico /tmp/ara1230-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1230-grafico-check.svg
	./bin/ara1230 demo > /dev/null
	./bin/ara1230 analyze exemplo/processos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
