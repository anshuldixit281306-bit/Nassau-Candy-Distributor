import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Nassau Candy - Route Efficiency Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    file_path = "Nassau Candy Distributor.csv"
    df = pd.read_csv(file_path)

    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d-%m-%Y')
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%d-%m-%Y')

    df['Shipping Lead Time'] = (df['Ship Date'] - df['Order Date']).dt.days

    factory_map = {
        'Wonka Bar - Nutty Crunch Surprise': "Lot's O' Nuts",
        'Wonka Bar - Fudge Mallows': "Lot's O' Nuts",
        'Wonka Bar - Scrumdiddlyumptious': "Lot's O' Nuts",
        'Wonka Bar -Scrumdiddlyumptious': "Lot's O' Nuts",
        'Wonka Bar - Milk Chocolate': "Wicked Choccy's",
        'Wonka Bar - Triple Dazzle Caramel': "Wicked Choccy's",
        'Laffy Taffy': "Sugar Shack",
        'SweeTARTS': "Sugar Shack",
        'Nerds': "Sugar Shack",
        'Fun Dip': "Sugar Shack",
        'Fizzy Lifting Drinks': "Sugar Shack",
        'Everlasting Gobstopper': "Secret Factory",
        'Hair Toffee': "The Other Factory",
        'Lickable Wallpaper': "Secret Factory",
        'Wonka Gum': "Secret Factory",
        'Kazookles': "The Other Factory"
    }

    df['Factory'] = df['Product Name'].map(factory_map)
    df['Route'] = df['Factory'] + " → " + df['State/Province']
    return df

df_raw = load_data()

st.sidebar.header("Filter & Controls")

min_date = df_raw['Order Date'].min().date()
max_date = df_raw['Order Date'].max().date()
date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

regions = ["All"] + list(df_raw['Region'].unique())
selected_region = st.sidebar.selectbox("Region", regions)

if selected_region != "All":
    available_states = list(df_raw[df_raw['Region'] == selected_region]['State/Province'].unique())
else:
    available_states = list(df_raw['State/Province'].unique())
selected_state = st.sidebar.selectbox("State / Province", ["All"] + available_states)

ship_modes = ["All"] + list(df_raw['Ship Mode'].unique())
selected_ship_mode = st.sidebar.selectbox("Ship Mode", ship_modes)

delay_threshold = st.sidebar.slider(
    "Lead-Time Delay Threshold (Days)",
    min_value=int(df_raw['Shipping Lead Time'].min()),
    max_value=int(df_raw['Shipping Lead Time'].max()),
    value=1300
)

df = df_raw.copy()
if len(date_range) == 2:
    df = df[(df['Order Date'].dt.date >= date_range[0]) & (df['Order Date'].dt.date <= date_range[1])]
if selected_region != "All":
    df = df[df['Region'] == selected_region]
if selected_state != "All":
    df = df[df['State/Province'] == selected_state]
if selected_ship_mode != "All":
    df = df[df['Ship Mode'] == selected_ship_mode]

df['Is Delayed'] = df['Shipping Lead Time'] > delay_threshold

st.title("Factory-to-Customer Shipping Route Efficiency Dashboard")
st.markdown("Interactive analytics and route efficiency analysis for **Nassau Candy Distributor**.")
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Shipments", f"{len(df):,}")
col2.metric("Avg Lead Time", f"{df['Shipping Lead Time'].mean():.1f} Days" if not df.empty else "N/A")
col3.metric("Delayed Shipments", f"{df['Is Delayed'].sum():,}")
col4.metric("Delay Rate", f"{(df['Is Delayed'].mean()*100):.1f}%" if not df.empty else "N/A")

st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs([
    "Route Efficiency Overview",
    "Geographic Shipping Map",
    "Ship Mode Comparison",
    "Route Drill-Down"
])

with tab1:
    st.subheader("Route Performance Leaderboard")

    route_summary = df.groupby(['Route', 'Factory', 'State/Province', 'Region']).agg(
        Total_Shipments=('Row ID', 'count'),
        Avg_Lead_Time=('Shipping Lead Time', 'mean'),
        Delayed_Orders=('Is Delayed', 'sum')
    ).reset_index()

    col_left, col_right = st.columns(2)

    with col_left:
        st.write("**Top 10 Most Efficient Routes (Fastest Lead Time)**")
        top_10 = route_summary.sort_values('Avg_Lead_Time').head(10)
        fig_top = px.bar(
            top_10,
            x='Avg_Lead_Time',
            y='Route',
            orientation='h',
            color='Avg_Lead_Time',
            color_continuous_scale='Greens_r',
            labels={'Avg_Lead_Time': 'Avg Lead Time (Days)'}
        )
        fig_top.update_layout(yaxis={'categoryorder':'total descending'})
        st.plotly_chart(fig_top, use_container_width=True)

    with col_right:
        st.write("**Bottom 10 Least Efficient Routes (Bottlenecks)**")
        bottom_10 = route_summary.sort_values('Avg_Lead_Time', ascending=False).head(10)
        fig_bot = px.bar(
            bottom_10,
            x='Avg_Lead_Time',
            y='Route',
            orientation='h',
            color='Avg_Lead_Time',
            color_continuous_scale='Reds',
            labels={'Avg_Lead_Time': 'Avg Lead Time (Days)'}
        )
        fig_bot.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_bot, use_container_width=True)

with tab2:
    st.subheader("Regional & State Shipping Lead Time Heatmap")

    state_summary = df.groupby('State/Province').agg(
        Avg_Lead_Time=('Shipping Lead Time', 'mean'),
        Shipment_Volume=('Row ID', 'count')
    ).reset_index()

    fig_map = px.choropleth(
        state_summary,
        locations='State/Province',
        locationmode="USA-states",
        color='Avg_Lead_Time',
        scope="usa",
        color_continuous_scale="YlOrRd",
        hover_data=['Shipment_Volume'],
        labels={'Avg_Lead_Time': 'Avg Lead Time (Days)'},
        title="US Map: State-Level Lead Time Efficiency"
    )
    st.plotly_chart(fig_map, use_container_width=True)

with tab3:
    st.subheader("Lead Time Performance by Shipping Method")

    fig_box = px.box(
        df,
        x='Ship Mode',
        y='Shipping Lead Time',
        color='Ship Mode',
        points="outliers",
        labels={'Shipping Lead Time': 'Lead Time (Days)'},
        title="Lead Time Distribution across Ship Modes"
    )
    st.plotly_chart(fig_box, use_container_width=True)

with tab4:
    st.subheader("State & Order Level Data Table")

    st.dataframe(
        df[['Order ID', 'Order Date', 'Ship Date', 'Shipping Lead Time', 'Factory', 'State/Province', 'Ship Mode', 'Sales']],
        use_container_width=True
    )
