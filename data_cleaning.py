import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import numpy as np

# data cleaning

df = pd.read_csv('india_housing_prices.csv')
df

df.describe()

# modifying data
# adding new columns - size_category
df['size_category'] = pd.cut(
    df['Size_in_SqFt'],
    bins=[0, 800, 1500, 2500, float('inf')],
    labels=['Tiny/Compact', 'Small', 'Medium', 'Large/Luxury']
)

# adding new columns - price_category

df['price_category'] = pd.cut(
    df['Price_in_Lakhs'],
    bins = [0, 20, 50, 100, 200, float('inf')],
    labels = ['Ultra Affordable', 'Affordable', 'Mid Range', 'Premium', 'Luxury']
)

# adding new columns - age_category

df['age_category'] = pd.cut(
    df['Age_of_Property'],
    bins = [0, 5, 20, 30, float('inf')],
    labels = ['Modern', 'Transitional', 'Retro', 'Vintage']
)

## dealing with amenities column
df['Amenities'] = df['Amenities'].apply(
    lambda x: ', '.join(sorted([i.strip() for i in x.split(',')]))
)

df['Amenities']

# adding new column - amenities_count
df['amenities_count'] = df['Amenities'].apply(
    lambda x: len([i.strip() for i in x.split(',')])
)

df.head()

# creating a column for each amenity
all_amenities = set()

df['Amenities'].apply(
    lambda x: all_amenities.update([i.strip() for i in x.split(',')])
)

print(all_amenities)

for amenity in all_amenities:
    df[amenity] = df['Amenities'].apply(
        lambda x: 'Yes' if amenity in x else 'No'
    )

df.head()


# adding city_category column

# Metro cities
metro_cities = [
    'Mumbai', 'Delhi', 'Kolkata', 'Chennai',
    'Bangalore', 'Hyderabad', 'Pune', 'Ahmedabad',
    'New Delhi'
]

# A-Class cities
a_class_cities = [
    'Agra', 'Allahabad', 'Bhopal', 'Chandigarh'
]

# Function to categorize cities
def categorize_city(city):
    
    if city in metro_cities:
        return 'Metro City'
    
    elif city in a_class_cities:
        return 'A-Class City'
    
    else:
        return 'B-Class City'

# Create new column
df['city_category'] = df['City'].apply(categorize_city)


df.head()

## scoring

# ==========================================
# REAL ESTATE INVESTMENT SCORING MODEL
# Grouped by city_category
# Final Score Normalized to 10
# ==========================================


# ==========================================
# FEATURE WEIGHTS
# ==========================================

weights = {
    'price': 2,
    'transport': 1,
    'parking': 1,
    'security': 1.25,
    'facing': 0.5,
    'furnished': 0.75,
    'availability': 0.5,
    'bhk': 1,
    'schools': 1,
    'hospitals': 1.25,
    'floor': 0.5,
    'size': 0.75,
    'age': 0.5
}


# ==========================================
# SCORING FUNCTIONS
# ==========================================

# Higher values are better
def positive_score(value, median, q3, weight):

    if value >= q3:
        return weight

    elif value >= median:
        return weight * 0.5

    else:
        return weight * 0.2


# Lower values are better
def negative_score(value, median, q3, weight):

    if value <= median:
        return weight

    elif value <= q3:
        return weight * 0.5

    else:
        return weight * 0.2


# ==========================================
# CATEGORICAL SCORE MAPS
# ==========================================

transport_map = {
    'High': weights['transport'],
    'Medium': weights['transport'] * 0.5,
    'Low': weights['transport'] * 0.2
}


parking_map = {
    'Yes': weights['parking'],
    'No': weights['parking'] * 0.2
}


security_map = {
    'Yes': weights['security'],
    'No': weights['security'] * 0.2
}


facing_map = {
    'East': weights['facing'],
    'North': weights['facing'],
    'West': weights['facing'] * 0.5,
    'South': weights['facing'] * 0.2
}


furnished_map = {
    'Furnished': weights['furnished'],
    'Semi-furnished': weights['furnished'] * 0.5,
    'Unfurnished': weights['furnished'] * 0.2
}


availability_map = {
    'Ready_to_Move': weights['availability'],
    'Under_Construction': weights['availability'] * 0.4
}


bhk_map = {
    1: weights['bhk'] * 0.3,
    2: weights['bhk'] * 0.7,
    3: weights['bhk'],
    4: weights['bhk'],
    5: weights['bhk']
}


# ==========================================
# APPLY CATEGORICAL SCORES
# ==========================================

df['transport_score'] = df['Public_Transport_Accessibility'].map(transport_map)

df['parking_score'] = df['Parking_Space'].map(parking_map)

df['security_score'] = df['Security'].map(security_map)

df['facing_score'] = df['Facing'].map(facing_map)

df['furnished_score'] = df['Furnished_Status'].map(furnished_map)

df['availability_score'] = df['Availability_Status'].map(availability_map)

df['bhk_score'] = df['BHK'].map(bhk_map)


# ==========================================
# GROUP BY CITY CATEGORY
# ==========================================

grouped = df.groupby('city_category')


# ==========================================
# CALCULATE MEDIANS & Q3
# ==========================================

# PRICE
median_price = grouped['Price_in_Lakhs'].transform('median')

q3_price = grouped['Price_in_Lakhs'].transform(
    lambda x: x.quantile(0.75)
)


# SCHOOLS
median_schools = grouped['Nearby_Schools'].transform('median')

q3_schools = grouped['Nearby_Schools'].transform(
    lambda x: x.quantile(0.75)
)


# HOSPITALS
median_hospitals = grouped['Nearby_Hospitals'].transform('median')

q3_hospitals = grouped['Nearby_Hospitals'].transform(
    lambda x: x.quantile(0.75)
)


# FLOOR
median_floor = grouped['Floor_No'].transform('median')

q3_floor = grouped['Floor_No'].transform(
    lambda x: x.quantile(0.75)
)


# SIZE
median_size = grouped['Size_in_SqFt'].transform('median')

q3_size = grouped['Size_in_SqFt'].transform(
    lambda x: x.quantile(0.75)
)


# AGE
median_age = grouped['Age_of_Property'].transform('median')

q3_age = grouped['Age_of_Property'].transform(
    lambda x: x.quantile(0.75)
)


# ==========================================
# NUMERICAL FEATURE SCORES
# ==========================================

# PRICE SCORE
# Lower price is better

df['price_score'] = df.apply(
    lambda row: negative_score(
        row['Price_in_Lakhs'],
        median_price[row.name],
        q3_price[row.name],
        weights['price']
    ),
    axis=1
)


# SCHOOL SCORE
df['school_score'] = df.apply(
    lambda row: positive_score(
        row['Nearby_Schools'],
        median_schools[row.name],
        q3_schools[row.name],
        weights['schools']
    ),
    axis=1
)


# HOSPITAL SCORE
df['hospital_score'] = df.apply(
    lambda row: positive_score(
        row['Nearby_Hospitals'],
        median_hospitals[row.name],
        q3_hospitals[row.name],
        weights['hospitals']
    ),
    axis=1
)


# FLOOR SCORE
df['floor_score'] = df.apply(
    lambda row: positive_score(
        row['Floor_No'],
        median_floor[row.name],
        q3_floor[row.name],
        weights['floor']
    ),
    axis=1
)


# SIZE SCORE
df['size_score'] = df.apply(
    lambda row: positive_score(
        row['Size_in_SqFt'],
        median_size[row.name],
        q3_size[row.name],
        weights['size']
    ),
    axis=1
)


# AGE SCORE
# Lower age is better

df['age_score'] = df.apply(
    lambda row: negative_score(
        row['Age_of_Property'],
        median_age[row.name],
        q3_age[row.name],
        weights['age']
    ),
    axis=1
)


# ==========================================
# FINAL INVESTMENT SCORE
# ==========================================

df['investment_score'] = (

    df['price_score'] +

    df['transport_score'] +

    df['parking_score'] +

    df['security_score'] +

    df['facing_score'] +

    df['furnished_score'] +

    df['availability_score'] +

    df['bhk_score'] +

    df['school_score'] +

    df['hospital_score'] +

    df['floor_score'] +

    df['size_score'] +

    df['age_score']

)


# ==========================================
# NORMALIZE SCORE TO 10
# ==========================================

total_weight = sum(weights.values())

df['investment_score'] = (
    df['investment_score'] / total_weight
) * 10


# ==========================================
# INVESTMENT CATEGORY
# ==========================================

def investment_category(score):

    if score >= 8.5:
        return 'Excellent'

    elif score >= 7:
        return 'Very Good'

    elif score >= 5:
        return 'Moderate'

    else:
        return 'Weak'


df['investment_category'] = df['investment_score'].apply(
    investment_category
)


# ==========================================
# CHECK RESULTS
# ==========================================

df[[
    'city_category',
    'Price_in_Lakhs',
    'investment_score',
    'investment_category'
]].head()

# Save cleaned dataframe

df.to_csv('cleaned_data.csv', index=False)