# preprocessing.py

def preprocess_data(df):

    # Internet percentage
    df['Internet_Percentage'] = (
        df['Internet']
        / df['Total_Schools']
    ) * 100


    # Electricity percentage
    df['Electricity_Percentage'] = (
        df['Electricity']
        / df['Total_Schools']
    ) * 100


    # Computer percentage
    df['Computer_Percentage'] = (
        df['Computers']
        / df['Total_Schools']
    ) * 100


    # Water percentage
    df['Water_Percentage'] = (
        df['Drinking_Water']
        / df['Total_Schools']
    ) * 100


    # Playground percentage
    df['Playground_Percentage'] = (
        df['Playground']
        / df['Total_Schools']
    ) * 100


    # Digital Library percentage
    df['Digital_Library_Percentage'] = (
        df['Digital_Library']
        / df['Total_Schools']
    ) * 100


    print("\n===== PREPROCESSED DATA =====")

    print(
        df[
            [
                'State_UT',
                'Internet_Percentage',
                'Electricity_Percentage',
                'Computer_Percentage',
                'Water_Percentage',
                'Playground_Percentage',
                'Digital_Library_Percentage'
            ]
        ].head()
    )

    return df