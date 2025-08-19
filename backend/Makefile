.PHONY: dev test fmt

dev:
\tpython -m flask --app app.run run --debug

test:
\tpytest -q

fmt:
\tpython -m pip install black >/dev/null 2>&1 || true
\tblack .
