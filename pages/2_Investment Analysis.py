# ==========================================
# IMPORT LIBRARIES
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px
from babel.numbers import format_currency


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title='Analysis Dashboard',
    page_icon='📍',
    layout='wide'
)



# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv("cleaned_data.csv")

city_coordinates = {

    'Chennai': [13.0827, 80.2707],
    'Pune': [18.5204, 73.8567],
    'Ludhiana': [30.9010, 75.8573],
    'Jodhpur': [26.2389, 73.0243],
    'Jaipur': [26.9124, 75.7873],
    'Durgapur': [23.5204, 87.3119],
    'Coimbatore': [11.0168, 76.9558],
    'Bilaspur': [22.0797, 82.1409],
    'New Delhi': [28.6139, 77.2090],
    'Ranchi': [23.3441, 85.3096],
    'Warangal': [17.9689, 79.5941],
    'Bangalore': [12.9716, 77.5946],
    'Nagpur': [21.1458, 79.0882],
    'Lucknow': [26.8467, 80.9462],
    'Silchar': [24.8333, 92.7789],
    'Dehradun': [30.3165, 78.0322],
    'Noida': [28.5355, 77.3910],
    'Gaya': [24.7955, 85.0002],
    'Jamshedpur': [22.8046, 86.2029],
    'Ahmedabad': [23.0225, 72.5714],
    'Hyderabad': [17.3850, 78.4867],
    'Faridabad': [28.4089, 77.3178],
    'Amritsar': [31.6340, 74.8723],
    'Kolkata': [22.5726, 88.3639],
    'Dwarka': [28.5921, 77.0460],
    'Vishakhapatnam': [17.6868, 83.2185],
    'Bhopal': [23.2599, 77.4126],
    'Indore': [22.7196, 75.8577],
    'Haridwar': [29.9457, 78.1642],
    'Mysore': [12.2958, 76.6394],
    'Patna': [25.5941, 85.1376],
    'Raipur': [21.2514, 81.6296],
    'Vijayawada': [16.5062, 80.6480],
    'Trivandrum': [8.5241, 76.9366],
    'Kochi': [9.9312, 76.2673],
    'Surat': [21.1702, 72.8311],
    'Gurgaon': [28.4595, 77.0266],
    'Mangalore': [12.9141, 74.8560],
    'Cuttack': [20.4625, 85.8828],
    'Bhubaneswar': [20.2961, 85.8245],
    'Guwahati': [26.1445, 91.7362],
    'Mumbai': [19.0760, 72.8777]

}

df['Latitude'] = df['City'].map(
    lambda x: city_coordinates[x][0]
)

df['Longitude'] = df['City'].map(
    lambda x: city_coordinates[x][1]
)


# ==========================================
# PAGE HEADER
# ==========================================

st.title("Real Estate Analysis Dashboard")


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Filters")

# ==========================================
# PRICE CATEGORY FILTER
# ==========================================

price_category_filter = st.sidebar.multiselect(

    "Price Category",

    options=df['price_category'].unique(),

    default=df['price_category'].unique()

)

# ==========================================
# INVESTMENT CATEGORY FILTER
# ==========================================

investment_category_filter = st.sidebar.multiselect(

    "Investment Category",

    options=df['investment_category'].unique(),

    default=df['investment_category'].unique()
)

# ==========================================
# AVAILABILITY STATUS FILTER
# ==========================================

availability_filter = st.sidebar.multiselect(

    "Availability Status",

    options=df['Availability_Status'].unique(),

    default=df['Availability_Status'].unique()

)

# ==========================================
# CITY CATEGORY FILTER
# ==========================================

city_category_filter = st.sidebar.multiselect(

    "Select City Category",

    options=df['city_category'].unique(),

    default=df['city_category'].unique()

)

# ==========================================
# BHK FILTER
# ==========================================

bhk_filter = st.sidebar.multiselect(

    "Select BHK",

    options=sorted(df['BHK'].unique()),

    default=sorted(df['BHK'].unique())

)

# ==========================================
# AMENITIES FILTER
# ==========================================

amenities_filter = st.sidebar.multiselect(

    "Amenities",

    options=[
        'Pool',
        'Playground',
        'Garden',
        'Clubhouse',
        'Gym'
    ]

)

# ==========================================
# FACING FILTER
# ==========================================

facing_filter = st.sidebar.multiselect(

    "Select Facing",

    options=df['Facing'].unique(),

    default=df['Facing'].unique()

)


# ==========================================
# FURNISHED STATUS FILTER
# ==========================================

furnished_filter = st.sidebar.multiselect(

    "Furnished Status",

    options=df['Furnished_Status'].unique(),

    default=df['Furnished_Status'].unique()

)


# ==========================================
# PROPERTY TYPE FILTER
# ==========================================

property_filter = st.sidebar.multiselect(

    "Property Type",

    options=df['Property_Type'].unique(),

    default=df['Property_Type'].unique()

)




# ==========================================
# APPLY FILTERS
# ==========================================


filtered_df = df[
    (df['price_category'].isin(price_category_filter)) &

    (df['city_category'].isin(city_category_filter)) &

    (df['Availability_Status'].isin(availability_filter)) &

    (df['BHK'].isin(bhk_filter)) &

    (df['Facing'].isin(facing_filter)) &

    (df['Furnished_Status'].isin(furnished_filter)) &

    (df['Property_Type'].isin(property_filter)) &

    (df['investment_category'].isin(investment_category_filter)) ]

# ==========================================
# APPLY AMENITIES FILTER
# ==========================================

for amenity in amenities_filter:

    filtered_df = filtered_df[
        filtered_df[amenity] == 'Yes'
    ]


st.write("")
st.write("")


# ==========================================
# MAIN LAYOUT
# LEFT → KPIs
# RIGHT → MAP
# ==========================================

left_col, right_col = st.columns([0.8, 2])


# ==========================================
# LEFT SECTION → KPI CARDS
# ==========================================

with left_col:


    def remove_outliers_iqr(dataframe, column):

        Q1 = dataframe[column].quantile(0.25)

        Q3 = dataframe[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_bound = Q1 - (1.5 * IQR)

        upper_bound = Q3 + (1.5 * IQR)

        cleaned_df = dataframe[
            (dataframe[column] >= lower_bound) &
            (dataframe[column] <= upper_bound)
        ]

        return cleaned_df


    # ==========================================
    # REMOVE OUTLIERS
    # ==========================================

    eda_df = filtered_df.copy() 


    eda_df = remove_outliers_iqr(
        eda_df,
        'Price_in_Lakhs'
    )


    eda_df = remove_outliers_iqr(
        eda_df,
        'Price_per_SqFt'
    )


    # ==========================================
    # KPI CALCULATIONS
    # ==========================================

    total_listings = filtered_df.shape[0]


    avg_price = round(
        eda_df['Price_in_Lakhs'].mean(),
        0
    )


    avg_area = round(
        filtered_df['Size_in_SqFt'].mean(),
        2
    )


    avg_price_per_sqft = round(
        eda_df['Price_per_SqFt'].mean(),
        2
    )

    avg_age_of_property = round(
        filtered_df['Age_of_Property'].mean(),
        2
    )

    avg_investment_score = round(
        filtered_df['investment_score'].mean(),
        2
    )


    # ==========================================
    # KPI TITLE
    # ==========================================

    st.subheader("📊 Key Metrics")


    # ==========================================
    # KPI 1
    # ==========================================

    st.metric(
        label="Total Listings",
        value=f"{total_listings:,}"
    )


    # ==========================================
    # KPI 2
    # ==========================================

    st.metric(
        label="Avg Price",
        value=format_currency(
    avg_price * 100000,
    'INR',
    locale='en_IN'
)
    )

    # ==========================================
    # KPI 4
    # ==========================================

    st.metric(
        label="Avg Price/SqFt",
        value=format_currency(
    avg_price_per_sqft * 100000,
    'INR',
    locale='en_IN'
)
    )


    # ==========================================
    # KPI 3
    # ==========================================

    st.metric(
        label="Avg Area",
        value=f"{avg_area} SqFt"
    )


    st.metric(
        label = "Avg Age of Properties",
        value = f"{avg_age_of_property} Years"
    )

    st.metric(
        label = "Avg Investment Score",
        value = f"{avg_investment_score}"
    )



# ==========================================
# RIGHT SECTION → INDIA MAP
# ==========================================

with right_col:


    st.subheader("Property Distribution Across India")


    # ==========================================
    # GROUP DATA
    # ==========================================

    city_map_data = (

        filtered_df.groupby(
            ['City', 'Latitude', 'Longitude']
        )

        .size()

        .reset_index(name='Property_Count')

    )


    # ==========================================
    # CREATE MAP
    # ==========================================

    fig = px.scatter_mapbox(

        city_map_data,

        lat='Latitude',

        lon='Longitude',

        size='Property_Count',

        color='Property_Count',

        hover_name='City',

        hover_data={
            'Property_Count': True
        },

        zoom=3.5,

        size_max=40,

        color_continuous_scale='viridis'

    )


    # ==========================================
    # MAP LAYOUT
    # ==========================================

    fig.update_layout(

        mapbox_style='carto-darkmatter',

        height=650,

        margin=dict(
            l=10,
            r=10,
            t=10,
            b=10
        )

    )


    # ==========================================
    # SHOW MAP
    # ==========================================

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================
# ROW 2
# TOP STATES & CITIES BY INVESTMENT SCORE
# ==========================================

st.write("")
st.write("")

col1, col2 = st.columns(2)


# ==========================================
# TOP 5 STATES
# ==========================================

with col1:


    top_cities = (

        filtered_df.groupby('City')['investment_score']

        .mean()

        .reset_index()

        .sort_values(
            by='investment_score',
            ascending=False
        )

        .head(5)

    )


    fig1 = px.bar(

        top_cities,

        y='City',

        x='investment_score',

        orientation='h',

        color='investment_score',

        title='Top 5 Cities by Avg Investment Score',

        template='plotly_dark',

        height=450,

        color_continuous_scale='viridis'

    )


    fig1.update_layout(

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        yaxis={
            'categoryorder':'total ascending'
        }

    )


    st.plotly_chart(
        fig1,
        use_container_width=True
    )



# ==========================================
# TOP 5 CITIES
# ==========================================

with col2:


    top_localities = (

        filtered_df.groupby('Locality')['investment_score']

        .mean()

        .reset_index()

        .sort_values(
            by='investment_score',
            ascending=False
        )

        .head(5)

    )


    fig2 = px.bar(

        top_localities,

        y='Locality',

        x='investment_score',

        orientation='h',

        color='investment_score',

        title='Top 5 Localities by Avg Investment Score',

        template='plotly_dark',

        height=450,

        color_continuous_scale='viridis'

    )


    fig2.update_layout(

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        yaxis={
            'categoryorder':'total ascending'
        }

    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )



# ==========================================
# ROW 3
# PROPERTY / OWNER / FACING ANALYSIS
# ==========================================

st.write("")
st.write("")


# ==========================================
# YEAR-WISE PROPERTY COUNT
# ==========================================

yearly_properties = (

    filtered_df.groupby('Year_Built')

    .size()

    .reset_index(name='Property_Count')

    .sort_values(by='Year_Built')

)


# ==========================================
# LINE CHART
# ==========================================

fig = px.line(

    yearly_properties,

    x='Year_Built',

    y='Property_Count',

    markers=True,

    title='Year-wise Property Count',

    template='plotly_dark',

    height=450

)


# ==========================================
# LAYOUT
# ==========================================

fig.update_layout(

    margin=dict(
        l=20,
        r=20,
        t=50,
        b=20
    ),

    xaxis_title='Year',

    yaxis_title='Property Count'

)


# ==========================================
# SHOW CHART
# ==========================================

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# AVG INVESTMENT SCORE ACROSS YEAR BUILT
# ==========================================

year_investment = (

    filtered_df.groupby('Year_Built')['investment_score']

    .mean()

    .reset_index()

    .sort_values(by='Year_Built')

)


# ==========================================
# LINE CHART
# ==========================================

fig = px.line(

    year_investment,

    x='Year_Built',

    y='investment_score',

    markers=True,

    title='Average Investment Score Across Year Built',

    template='plotly_dark',

    height=450

)


# ==========================================
# LAYOUT
# ==========================================

fig.update_layout(

    margin=dict(
        l=20,
        r=20,
        t=50,
        b=20
    ),

    xaxis_title='Year Built',

    yaxis_title='Average Investment Score'

)


# ==========================================
# SHOW CHART
# ==========================================

st.plotly_chart(
    fig,
    use_container_width=True
)


col3, col4, col5 = st.columns(3)


# ==========================================
# PROPERTY TYPE VS INVESTMENT SCORE
# ==========================================

with col3:


    property_score = (

        filtered_df.groupby('Property_Type')['investment_score']

        .mean()

        .reset_index()

        .sort_values(
            by='investment_score',
            ascending=False
        )

    )


    fig3 = px.bar(

        property_score,

        x='Property_Type',

        y='investment_score',

        color='investment_score',

        title='Property Type vs Avg Investment Score',

        template='plotly_dark',

        height=420,

        color_continuous_scale='viridis'

    )


    fig3.update_layout(

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        xaxis_title='Property Type',

        yaxis_title='Avg Investment Score'

    )


    st.plotly_chart(
        fig3,
        use_container_width=True
    )



# ==========================================
# OWNER TYPE VS INVESTMENT SCORE
# ==========================================

with col4:


    owner_score = (

        filtered_df.groupby('Owner_Type')['investment_score']

        .mean()

        .reset_index()

        .sort_values(
            by='investment_score',
            ascending=False
        )

    )


    fig4 = px.bar(

        owner_score,

        y='Owner_Type',

        x='investment_score',

        orientation='h',

        color='investment_score',

        title='Owner Type vs Avg Investment Score',

        template='plotly_dark',

        height=420,

        color_continuous_scale='viridis'

    )


    fig4.update_layout(

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        yaxis={
            'categoryorder':'total ascending'
        }

    )


    st.plotly_chart(
        fig4,
        use_container_width=True
    )



# ==========================================
# FACING VS INVESTMENT SCORE
# ==========================================

with col5:


    facing_score = (

        filtered_df.groupby('Facing')['investment_score']

        .mean()

        .reset_index()

        .sort_values(
            by='investment_score',
            ascending=False
        )

    )


    fig5 = px.bar(

        facing_score,

        x='Facing',

        y='investment_score',

        color='investment_score',

        title='Facing vs Avg Investment Score',

        template='plotly_dark',

        height=420,

        color_continuous_scale='viridis'

    )


    fig5.update_layout(

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        xaxis_title='Facing Direction',

        yaxis_title='Avg Investment Score'

    )


    st.plotly_chart(
        fig5,
        use_container_width=True
    )


# ==========================================
# FILTERED PROPERTY TABLE
# ==========================================

st.write("")
st.write("")

st.subheader("🏠 Listings You Might Like...")


# ==========================================
# SELECT REQUIRED COLUMNS
# ==========================================

display_df = filtered_df[[
    
    'ID',

    'State',

    'City',

    'Locality',

    'Price_in_Lakhs',

    'Size_in_SqFt',

    'Price_per_SqFt',

    'BHK',

    'Floor_No',

    'Availability_Status'

]].copy()


# ==========================================
# RENAME COLUMNS
# ==========================================

display_df.columns = [

    'Property ID',

    'State',

    'City',

    'Location',

    'Price (Lakhs)',

    'Area (SqFt)',

    'Price/SqFt (INR)',

    'BHK',

    'Floor No',

    'Availability Status'

]


# ==========================================
# ROUND VALUES
# ==========================================

display_df['Price (Lakhs)'] = (
    display_df['Price (Lakhs)']
    .round(2)
)

display_df['Price/SqFt (INR)'] = (
    round(display_df['Price/SqFt (INR)'] * 100000, 2)
)


# ==========================================
# DISPLAY TABLE
# ==========================================

st.dataframe(

    display_df,

    use_container_width=True,

    height=500

)
