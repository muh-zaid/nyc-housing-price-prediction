# NYC Housing Market Analysis and Price Prediction

An individual course project (CISC-5380) by Muhammad Zaid Maqsood
analyzing New York City housing prices and building price-prediction
models from property attributes, subway proximity, and neighborhood
crime counts.

## Overview

The project combines three datasets: housing listings with price,
bedrooms, bathrooms, square footage, property type, borough, and
coordinates; MTA subway station locations; and NYPD complaint records.
After cleaning, the analysis dataset contains 3,763 listings, 496
subway stations, and 433,275 crime records. Cleaned listing prices
average about $1.226M with a median of $838,000.

Three research questions structure the notebook:

1. How do internal property attributes (bedrooms, bathrooms, square
   footage, home type) affect borough-specific property prices?
2. How does proximity to subway stations relate to housing cost,
   especially in the outer boroughs versus Manhattan?
3. What is the relationship between neighborhood-level crime rates and
   property prices?

## Repository structure

```
notebooks/nyc_housing_price_prediction.ipynb   analysis notebook
data/README.md                                 data sources and placement
scripts/download_open_data.py                  downloads the open-data files
requirements.txt                               Python dependencies
```

The data files themselves are not committed; see `data/README.md` for
sources, expected filenames, schemas, and checksums.

## Method

- Preprocessing: column normalization, borough mapping from
  sublocality, numeric coercion, deduplication, an NYC bounding-box
  coordinate filter, price trimming to the 5th-95th percentiles, and
  KNN imputation of missing bathroom counts.
- Exploratory analysis: price, size, bedroom, and bathroom
  distributions, borough comparisons, correlations, and a geographic
  price map.
- Price models: log-price ordinary least squares (statsmodels) and a
  random forest tuned with `RandomizedSearchCV`, both on an 80/20
  train/test split (`random_state=42`) using bedrooms, bathrooms,
  square footage, and borough and property-type indicators.
- Subway analysis: haversine distance to the nearest station and a
  within-500m indicator, related to log price in a regression with
  property-attribute controls.
- Crime analysis: count of complaints within 2 km of each listing
  (BallTree), log-transformed, related to log price in a regression
  with property-attribute controls.

## Results

Main price models (test set, same split for all model sections):

| Model | Result |
|---|---|
| OLS | train R2 0.548; test log-RMSE 0.5537 |
| Random forest | test log-RMSE 0.4004; price RMSE $768,239; MAPE 31.73% |

Random forest feature importances: bathrooms 0.341, square footage
0.253, Manhattan indicator 0.129, bedrooms 0.118. In the OLS model,
the bedroom coefficient is near zero and not significant (p = 0.811)
once bathrooms and square footage are included.

Borough patterns: Manhattan averages about $998 per square foot
versus about $386 in the Bronx, and 85.6% of Manhattan listings are
within 500 m of a subway station versus 37.1% in the outer boroughs.

Subway proximity: listings within 500 m of a station have a 27.60%
price premium in the regression adjusting for bedrooms, bathrooms, and
square footage (p < 0.001).

Crime: log crime count within 2 km has a positive association with
log price, +16.46% per one-unit increase in log crime count, adjusting
for bedrooms, bathrooms, and square footage. The overall price and log-crime correlation is
+0.245.

## How to run

1. Install dependencies: `pip install -r requirements.txt`
2. Obtain the three CSV files and place them in `data/` with the exact
   filenames in `data/README.md`. The subway and crime files can be
   fetched with `python scripts/download_open_data.py`; the housing
   file is placed manually.
3. Open `notebooks/nyc_housing_price_prediction.ipynb` and run the
   cells in order. The notebook reads the CSVs from `../data/`.
