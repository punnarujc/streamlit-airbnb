.PHONY: setup run clean

setup:
	uv init --app --no-workspace || true
	uv add streamlit plotly pandas numpy pymongo

run:
	uv run streamlit run app.py

clean:
	rm -rf .venv
	rm -rf .uv
