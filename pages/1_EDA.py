# ==========================================
# IMPORT LIBRARIES
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title='EDA',
    page_icon='📊',
    layout='wide'
)



# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv("cleaned_data.csv")


# ==========================================
# PAGE TITLE
# ==========================================

st.title("📊 Exploratory Data Analysis")


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Filters")


# City Category Filter
city_filter = st.sidebar.multiselect(
    "Select City Category",
    options=df['city_category'].unique(),
    default=df['city_category'].unique()
)


# BHK Filter
bhk_filter = st.sidebar.multiselect(
    "Select BHK",
    options=sorted(df['BHK'].unique()),
    default=sorted(df['BHK'].unique())
)


# Furnished Status Filter
furnished_filter = st.sidebar.multiselect(
    "Select Furnished Status",
    options=df['Furnished_Status'].unique(),
    default=df['Furnished_Status'].unique()
)


# Availability Status
availability_filter = st.sidebar.multiselect(
    "Availability Status",
    options=df['Availability_Status'].unique(),
    default=df['Availability_Status'].unique()
)



# ==========================================
# FILTER DATA
# ==========================================

filtered_df = df[

    (df['city_category'].isin(city_filter)) &

    (df['BHK'].isin(bhk_filter)) &

    (df['Furnished_Status'].isin(furnished_filter)) &

    (df['Availability_Status'].isin(availability_filter))

]


# ==========================================
# OUTLIER REMOVAL FUNCTION
# ==========================================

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


# Remove outliers from Price per SqFt
eda_df = remove_outliers_iqr(
    eda_df,
    'Price_per_SqFt'
)


# Remove outliers from Price
eda_df = remove_outliers_iqr(
    eda_df,
    'Price_in_Lakhs'
)


# Remove outliers from Size
eda_df = remove_outliers_iqr(
    eda_df,
    'Size_in_SqFt'
)


# ==========================================
# SECTION 1
# PRICE & SIZE ANALYSIS
# ==========================================

with st.expander("📈 Price & Size Analysis", expanded=True):


    # ==========================================
    # ROW 1
    # Q1 + Q2
    # ==========================================

    col1, col2 = st.columns(2)


    # Q1 - Price Distribution
    with col1:

        fig1 = px.histogram(
            eda_df,
            x='Price_in_Lakhs',
            nbins=20,
            title='Distribution of Property Prices',
            template='plotly_dark',
            height=400
        )

        fig1.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(fig1, use_container_width=True)


    # Q2 - Size Distribution
    with col2:

        fig2 = px.histogram(
            eda_df,
            x='Size_in_SqFt',
            nbins=20,
            title='Distribution of Property Sizes',
            template='plotly_dark',
            height=400
        )

        fig2.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(fig2, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 2
    # Q3 + Q4
    # ==========================================

    col3, col4 = st.columns(2)


    # Q3 - Price per SqFt by Property Type
    with col3:

        fig3 = px.box(
            eda_df,
            y='Property_Type',
            x='Price_per_SqFt',
            title='Price per SqFt by Property Type',
            template='plotly_dark',
            height=400
        )

        fig3.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(fig3, use_container_width=True)


    # Q4 - Relationship Between Property Size and Price
    with col4:

        fig4 = px.scatter(
            eda_df,
            x='Size_in_SqFt',
            y='Price_in_Lakhs',
            color='city_category',
            opacity=0.5,
            title='Relationship Between Property Size and Price',
            template='plotly_dark',
            height=400
        )

        fig4.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(fig4, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 3
    # Q5
    # ==========================================

    col5, col6 = st.columns(2)


    # Q5 - Outliers in Price per SqFt
    with col5:

        fig5 = px.box(
            eda_df,
            x='Price_per_SqFt',
            title='Outliers in Price per SqFt',
            template='plotly_dark',
            height=400
        )

        fig5.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(fig5, use_container_width=True)


    # Q5 - Outliers in Property Size
    with col6:

        fig6 = px.box(
            eda_df,
            x='Size_in_SqFt',
            title='Outliers in Property Size',
            template='plotly_dark',
            height=400
        )

        fig6.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(fig6, use_container_width=True)


# ==========================================
# SECTION 2
# LOCATION BASED ANALYSIS
# ==========================================

with st.expander("📍 Location Based Analysis", expanded=False):


    # ==========================================
    # ROW 1
    # Q6 + Q7
    # ==========================================

    col7, col8 = st.columns(2)


    # Q6 - Average Price per SqFt by State
    with col7:

        state_price = (
            eda_df.groupby('State')['Price_per_SqFt']
            .mean()
            .reset_index()
            .sort_values(
                by='Price_per_SqFt',
                ascending=False
            )
        )

        fig7 = px.bar(
            state_price,
            y='State',
            x='Price_per_SqFt',
            orientation='h',
            title='Average Price per SqFt by State',
            template='plotly_dark',
            height=500
        )

        fig7.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            yaxis={'categoryorder':'total ascending'}
        )

        st.plotly_chart(fig7, use_container_width=True)


    # Q7 - Average Property Price by city
    with col8:

        city_price = (
            eda_df.groupby('City')['Price_in_Lakhs']
            .mean()
            .reset_index()
            .sort_values(
                by='Price_in_Lakhs',
                ascending=False
            )
            .head(15)
        )

        fig8 = px.bar(
            city_price,
            y='City',
            x='Price_in_Lakhs',
            orientation='h',
            title='Average Property Price by City',
            template='plotly_dark',
            height=500
        )

        fig8.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            yaxis={'categoryorder':'total ascending'}
        )

        st.plotly_chart(fig8, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 2
    # Q8 + Q9
    # ==========================================

    col9, col10 = st.columns(2)


    # Q8 - Median Property Age by Locality
    with col9:

        locality_age = (
            eda_df.groupby('Locality')['Age_of_Property']
            .median()
            .reset_index()
            .sort_values(
                by='Age_of_Property',
                ascending=False
            )
            .head(15)
        )

        fig9 = px.bar(
            locality_age,
            y='Locality',
            x='Age_of_Property',
            orientation='h',
            title='Median Property Age by Locality',
            template='plotly_dark',
            height=500
        )

        fig9.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            yaxis={'categoryorder':'total ascending'}
        )

        st.plotly_chart(fig9, use_container_width=True)


    # Q9 - BHK Distribution Across Cities
    with col10:

        fig10 = px.histogram(
            eda_df,
            x='City',
            color='BHK',
            barmode='group',
            title='BHK Distribution Across Cities',
            template='plotly_dark',
            height=500
        )

        fig10.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(fig10, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 3
    # Q10
    # ==========================================

    st.subheader("🏆 Top 5 Most Expensive Localities")


    top_localities = (
        eda_df.groupby('Locality')['Price_per_SqFt']
        .mean()
        .reset_index()
        .sort_values(
            by='Price_per_SqFt',
            ascending=False
        )
        .head(5)
    )


    top_localities['Price_per_SqFt'] = (
        top_localities['Price_per_SqFt']
        .round(2)
    )


    top_localities.index = (
        top_localities.index + 1
    )


    st.dataframe(
        top_localities,
        use_container_width=True
    )


# ==========================================
# SECTION 3
# FEATURE RELATIONSHIPS & CORRELATION
# ==========================================

with st.expander("📊 Feature Relationships & Correlation", expanded=False):



    # ==========================================
    # Q11 - CORRELATION HEATMAP
    # ==========================================

    st.subheader("🔗 Correlation Heatmap")


    correlation_columns = [

        'Price_in_Lakhs',

        'Price_per_SqFt',

        'Size_in_SqFt',

        'Nearby_Schools',

        'Nearby_Hospitals',

        'Age_of_Property',

        'Floor_No',

        'investment_score'
    ]


    correlation_matrix = (
        eda_df[correlation_columns]
        .corr(numeric_only=True)
    )


    fig12 = px.imshow(
        correlation_matrix,
        text_auto=True,
        aspect='auto',
        color_continuous_scale='viridis',
        title='Correlation Between Numeric Features'
    )


    fig12.update_layout(
        template='plotly_dark',
        height=600,
        margin=dict(l=20, r=20, t=50, b=20)
    )


    st.plotly_chart(fig12, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 1
    # Q12 + Q13
    # ==========================================

    col11, col12 = st.columns(2)


    # Q12 - Schools vs Price per SqFt
    with col11:

        fig13 = px.scatter(
            eda_df,
            x='Nearby_Schools',
            y='Price_per_SqFt',
            opacity=0.5,
            trendline='ols',
            title='Nearby Schools vs Price per SqFt',
            template='plotly_dark',
            height=450
        )


        fig13.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )


        st.plotly_chart(fig13, use_container_width=True)


    # Q13 - Hospitals vs Price per SqFt
    with col12:

        fig14 = px.scatter(
            eda_df,
            x='Nearby_Hospitals',
            y='Price_per_SqFt',
            opacity=0.5,
            trendline='ols',
            title='Nearby Hospitals vs Price per SqFt',
            template='plotly_dark',
            height=450
        )


        fig14.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )


        st.plotly_chart(fig14, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 2
    # Q14 + Q15
    # ==========================================

    col13, col14 = st.columns(2)


    # Q14 - Price by Furnished Status
    with col13:

        fig15 = px.box(
            eda_df,
            y='Furnished_Status',
            x='Price_in_Lakhs',
            color='Furnished_Status',
            title='Price by Furnished Status',
            template='plotly_dark',
            height=450
        )


        fig15.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )


        st.plotly_chart(fig15, use_container_width=True)


    # Q15 - Price per SqFt by Facing Direction
    with col14:

        fig16 = px.box(
            eda_df,
            y='Facing',
            x='Price_per_SqFt',
            color='Facing',
            title='Price per SqFt by Facing Direction',
            template='plotly_dark',
            height=450
        )


        fig16.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )


        st.plotly_chart(fig16, use_container_width=True)

# ==========================================
# SECTION 4
# INVESTMENT / AMENITIES / OWNERSHIP ANALYSIS
# ==========================================

with st.expander("🏠 Investment / Amenities / Ownership Analysis", expanded=False):


    # ==========================================
    # ROW 1
    # Q16 + Q17
    # ==========================================

    col15, col16 = st.columns(2)


    # Q16 - Owner Type Distribution
    with col15:

        owner_counts = (
            eda_df['Owner_Type']
            .value_counts()
            .reset_index()
        )

        owner_counts.columns = [
            'Owner_Type',
            'Count'
        ]


        fig17 = px.bar(
            owner_counts,
            x='Owner_Type',
            y='Count',
            color='Owner_Type',
            title='Properties by Owner Type',
            template='plotly_dark',
            height=450
        )


        fig17.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )


        st.plotly_chart(fig17, use_container_width=True)


    # Q17 - Availability Status Distribution
    with col16:

        availability_counts = (
            eda_df['Availability_Status']
            .value_counts()
            .reset_index()
        )

        availability_counts.columns = [
            'Availability_Status',
            'Count'
        ]


        fig18 = px.bar(
            availability_counts,
            x='Availability_Status',
            y='Count',
            color='Availability_Status',
            title='Properties by Availability Status',
            template='plotly_dark',
            height=450
        )


        fig18.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )


        st.plotly_chart(fig18, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 2
    # Q18 + Q19
    # ==========================================

    col17, col18 = st.columns(2)


    # Q18 - Parking Space vs Property Price
    with col17:

        fig19 = px.bar(
            eda_df,
            y='Parking_Space',
            x='Price_in_Lakhs',
            color='Parking_Space',
            title='Effect of Parking Space on Property Price',
            template='plotly_dark',
            height=450
        )


        fig19.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )


        st.plotly_chart(fig19, use_container_width=True)


    # Q19 - Amenities Count vs Price per SqFt
    with col18:

        fig20 = px.scatter(
            eda_df,
            x='amenities_count',
            y='Price_per_SqFt',
            color='city_category',
            opacity=0.5,
            trendline='ols',
            title='Amenities Count vs Price per SqFt',
            template='plotly_dark',
            height=450
        )


        fig20.update_layout(
            margin=dict(l=20, r=20, t=50, b=20)
        )


        st.plotly_chart(fig20, use_container_width=True)


    st.write("")
    st.write("")


    # ==========================================
    # ROW 3
    # Q20
    # ==========================================

    st.subheader("🚇 Public Transport Accessibility Analysis")


    transport_price = (
        eda_df.groupby(
            'Public_Transport_Accessibility'
        )['Price_per_SqFt']
        .mean()
        .reset_index()
    )


    transport_price['Price_per_SqFt'] = (
        transport_price['Price_per_SqFt']
        .round(2)
    )


    fig21 = px.bar(
        transport_price,
        x='Public_Transport_Accessibility',
        y='Price_per_SqFt',
        color='Public_Transport_Accessibility',
        title='Public Transport Accessibility vs Price per SqFt',
        template='plotly_dark',
        height=450
    )


    fig21.update_layout(
        margin=dict(l=20, r=20, t=50, b=20),
        showlegend=False
    )


    st.plotly_chart(fig21, use_container_width=True)