import streamlit as st
import pymongo
import pandas as pd
import plotly.express as px
from bson.decimal128 import Decimal128

# Configure page settings
st.set_page_config(page_title="Airbnb Insights", page_icon="🏠", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    .main .block-container {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("🏠 Airbnb Insights Dashboard")
st.markdown("Explore insights from the global Airbnb dataset.")

# MongoDB connection and Data Loading
@st.cache_resource
def init_connection():
    return pymongo.MongoClient(st.secrets["mongo"]["uri"])

@st.cache_data(ttl=3600)
def load_data():
    client = init_connection()
    db = client.sample_airbnb
    collection = db.listingsAndReviews

    # Projection to fetch only necessary fields for performance
    projection = {
        'price': 1,
        'property_type': 1,
        'room_type': 1,
        'address.country': 1,
        'availability.availability_365': 1
    }

    cursor = collection.find({}, projection)

    # Process data
    data = []
    for doc in cursor:
        def get_decimal(val):
            return float(str(val)) if isinstance(val, Decimal128) else float(val) if val is not None else None

        row = {
            'price': get_decimal(doc.get('price')),
            'property_type': doc.get('property_type'),
            'room_type': doc.get('room_type'),
        }

        # Handle Nested Address
        address = doc.get('address', {})
        row['country'] = address.get('country')

        # Handle Nested Availability
        avail = doc.get('availability', {})
        row['availability_365'] = avail.get('availability_365', 0)

        data.append(row)

    df = pd.DataFrame(data)

    # Clean up property types
    df['property_type'] = df['property_type'].fillna('Other')
    top_props = df['property_type'].value_counts().nlargest(10).index
    df.loc[~df['property_type'].isin(top_props), 'property_type'] = 'Other'

    return df

with st.spinner('Loading data from MongoDB...'):
    try:
        df = load_data()
        st.success(f"Successfully loaded {len(df)} listings!")
    except Exception as e:
        st.error(f"Failed to load data: {e}")
        st.stop()

template = "plotly_dark"

col1, col2 = st.columns(2)

with col1:
    # 1. Property Type Distribution (Bar Chart)
    st.subheader("1. Property Type Distribution")
    prop_counts = df['property_type'].value_counts().reset_index()
    prop_counts.columns = ['Property Type', 'Count']
    fig1 = px.bar(prop_counts, x='Property Type', y='Count', template=template, color='Count', color_continuous_scale='Viridis')
    st.plotly_chart(fig1, width='stretch')

    # 3. Room Type Distribution (Donut Chart)
    st.subheader("3. Room Type Distribution")
    fig3 = px.pie(df, names='room_type', hole=0.5, template=template, color_discrete_sequence=px.colors.sequential.RdBu)
    fig3.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig3, width='stretch')

with col2:
    # 2. Listings by Country (Bar Chart)
    st.subheader("2. Listings by Country")
    country_counts = df['country'].value_counts().reset_index()
    country_counts.columns = ['Country', 'Count']
    fig2 = px.bar(country_counts, x='Country', y='Count', template=template, color='Count', color_continuous_scale='Teal')
    st.plotly_chart(fig2, width='stretch')

    # 4. Average Price by Country (Bar Chart)
    st.subheader("4. Average Price by Country")
    avg_price = df.groupby('country')['price'].mean().reset_index().sort_values('price', ascending=False)
    fig4 = px.bar(avg_price, x='country', y='price', template=template, color='price', color_continuous_scale='Sunset')
    st.plotly_chart(fig4, width='stretch')

# 5. Availability (365 days) Distribution (Line Chart)
st.subheader("5. Availability (365 days) Distribution")
# Group by availability days to get the count for each day (0 to 365)
avail_counts = df['availability_365'].value_counts().sort_index().reset_index()
avail_counts.columns = ['Days Available', 'Number of Listings']
fig5 = px.line(avail_counts, x='Days Available', y='Number of Listings', template=template)
# Add area fill for a cooler look
fig5.update_traces(fill='tozeroy')
st.plotly_chart(fig5, width='stretch')
