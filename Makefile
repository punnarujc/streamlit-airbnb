.PHONY: setup run clean

setup:
	uv venv
	source .venv/bin/activate && uv pip install streamlit pymongo pandas plotly

run:
	source .venv/bin/activate && streamlit run app.py

clean:
	rm -rf .venv
	find . -type d -name "__pycache__" -exec rm -rf {} +
