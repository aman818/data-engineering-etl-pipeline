def transform_data(df):
    # Select required columns safely
    df_clean = df.loc[:, ['id', 'name', 'email', 'address', 'company']].copy()

    # Extract city safely
    df_clean['city'] = df_clean['address'].apply(
        lambda x: x.get('city') if isinstance(x, dict) else None
    )

    # Extract company name safely
    df_clean['company'] = df_clean['company'].apply(
        lambda x: x.get('name') if isinstance(x, dict) else None
    )

    # Drop original nested column
    df_clean = df_clean.drop(columns=['address'])

    # Remove duplicates
    df_clean = df_clean.drop_duplicates()

    # Handle nulls
    df_clean = df_clean.dropna()

    print("✅ Data Transformed Successfully")
    print(df_clean.head())
    df_clean.to_csv("data/processed/clean_data.csv", index=False)
    return df_clean