.PHONY: setup run clean

setup:
	uv init --app --no-workspace || true

run:
	uv run streamlit run app.py

clean:
	rm -rf .venv
	rm -rf .uv
