# eda.py

def perform_eda(df):

    print("\n===== DATASET SHAPE =====")
    print(df.shape)

    print("\n===== DATASET INFO =====")
    print(df.info())

    print("\n===== NULL VALUES =====")
    print(df.isnull().sum())

    print("\n===== DESCRIPTIVE STATISTICS =====")
    print(df.describe())

    print("\n===== LOWEST ENROLLMENT STATES =====")

    low_enroll = df.sort_values(
        by='Enroll_16_17'
    )

    print(
        low_enroll[
            ['State_UT','Enroll_16_17']
        ].head(10)
    )


    print("\n===== LOWEST ELECTRICITY STATES =====")

    low_electricity = df.sort_values(
        by='Electricity'
    )

    print(
        low_electricity[
            ['State_UT','Electricity']
        ].head(10)
    )


    print("\n===== LOWEST INTERNET STATES =====")

    low_internet = df.sort_values(
        by='Internet'
    )

    print(
        low_internet[
            ['State_UT','Internet']
        ].head(10)
    )