# analytics.py

def perform_analytics(df):

    print("\n===== LOW ENROLLMENT + LOW INTERNET =====")

    analytics_data = df[
        [
            'State_UT',
            'Enroll_16_17',
            'Internet_Percentage'
        ]
    ]

    result = analytics_data.sort_values(
        by=[
            'Enroll_16_17',
            'Internet_Percentage'
        ]
    )

    print(
        result.head(10)
    )


    print("\n===== CORRELATION ANALYSIS =====")

    correlation = df[
        [
            'Internet_Percentage',
            'Enroll_16_17'
        ]
    ].corr()

    print(correlation)