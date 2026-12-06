import pandas as pd

#Data is loaded
df=pd.read_csv('owid_energy.csv')
print(df.head(3))

#Null values are removed from the iso_code column
df_countries=df[df['iso_code'].notna()]
print(df_countries.head(3))

#Narrow down the time frama to include only the years from 2000 onwards
df_countries = df_countries[(df_countries['year'] >= 2000) & (df_countries['year'] <= 2024)]
print(df_countries.head(5))

#The necessary columns are selected
selected_colums= ['iso_code', 'country','year','population', # Time identifiers
                  'gdp',#PIB
                  'total_energy_twh','total_energy_per_gdp_kwh_per_dollar',#energy effiency and emissions
                  'electricity_carbon_intensity_gco2eq_per_kwh',
                  'electricity_emissions_mtco2eq',
                  'renewables_electricity_share_pct',
                  'fossil_fuels_electricity_share_pct',
                  'solar_electricity_twh',
                  'wind_electricity_twh'

]

df_clean=df_countries[selected_colums]

print(df_clean.head(5))

#Checking the nulls values in the dataset
print(df_clean.isna().sum())

#The dataset is separated into two(dim_countries and fact_energy_efficiency)
# Dim_countries
countries=['iso_code','country']
dim_countries=df_clean[countries].drop_duplicates()
dim_countries.shape
dim_countries.head(5)

#Creation of the fact_energy_efficiency
fact_energy_efficiency=df_clean.drop(columns=['country'])

#The two tables are exported to CSV
dim_countries.to_csv('dim_countries.csv', index=False)
fact_energy_efficiency.to_csv('fact_energy_efficiency.csv', index=False)

print(df_clean[df_clean['iso_code'] == 'CRI'].tail(3))