# GEMINI.md - Airbnb Insights Dashboard

## The Architecture
We are building a robust Streamlit application powered by MongoDB.
* **Package Manager:** `uv` (for blazingly fast dependency management and virtual environments).
* **Data Source:** MongoDB Atlas (`sample_airbnb` dataset).
* **Frontend:** Streamlit with Plotly and Pandas for rendering distinct analytical charts.

## 1. Environment Setup

First, let's get the environment bootstrapped using `uv`. It's lightweight and respects your time.

```bash
# Initialize a new project and virtual environment
uv venv
source .venv/bin/activate

# Install the required dependencies
uv pip install streamlit pymongo pandas plotly
```

## 2. Dashboard Insights & Features

The dashboard successfully loads the `sample_airbnb.listingsAndReviews` collection and processes it into a comprehensive Pandas DataFrame. To maintain performance, the MongoDB query uses a tailored projection to extract only necessary fields.

1. **Property Type Distribution** (Bar Chart): Visualizes the market share of property types (e.g., Apartments, Houses).
2. **Listings by Country** (Bar Chart): Shows the volume of Airbnb listings across different nations.
3. **Room Type Distribution** (Donut Chart): Breaks down Entire home/apt vs. Private/Shared rooms.
4. **Average Price by Country** (Bar Chart): Ranks countries by their average Airbnb listing price.
5. **Availability (365 days) Distribution** (Line Chart): Shows how many days per year listings are open for booking.
