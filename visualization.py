# visualization.py

import matplotlib.pyplot as plt
import seaborn as sns


# 1. Low internet states
def internet_visual(df):

    plt.figure(figsize=(12,6))

    low_internet = df.sort_values(
        'Internet_Percentage'
    ).head(10)

    sns.barplot(
        data=low_internet,
        x='Internet_Percentage',
        y='State_UT'
    )

    plt.title(
        "Top 10 States with Lowest Internet Access"
    )

    plt.xlabel(
        "Internet Percentage"
    )

    plt.ylabel(
        "State/UT"
    )

    plt.tight_layout()
    plt.show()



# 2. Low enrollment states
def enrollment_visual(df):

    plt.figure(figsize=(12,6))

    low_enroll = df.sort_values(
        'Enroll_16_17'
    ).head(10)

    sns.barplot(
        data=low_enroll,
        x='Enroll_16_17',
        y='State_UT'
    )

    plt.title(
        "Top 10 States with Lowest Enrollment"
    )

    plt.xlabel(
        "Enrollment Rate"
    )

    plt.ylabel(
        "State/UT"
    )

    plt.tight_layout()
    plt.show()



# 3. Correlation heatmap
def heatmap_visual(df):

    plt.figure(figsize=(12,8))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap='coolwarm'
    )

    plt.title(
        "Education & Resource Correlation"
    )

    plt.tight_layout()
    plt.show()