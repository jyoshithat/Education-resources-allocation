from collection import load_data

infra, enroll = load_data()

print("\n===== INFRASTRUCTURE COLUMNS =====")
print(infra.columns)

print("\n===== ENROLLMENT COLUMNS =====")
print(enroll.columns)

# =====================================
# DATA CLEANING
# =====================================

from cleaning import clean_data


infra_clean, enroll_clean = clean_data(
    infra,
    enroll
)

print("\n===== CLEANED INFRA =====")

print(
    infra_clean.head()
)

print("\n===== CLEANED ENROLLMENT =====")

print(
    enroll_clean.head()
)

# =====================================
# DATA MERGING
# =====================================

from merging import merge_data

merged_data = merge_data(

    infra_clean,
    enroll_clean
)

print("\n===== MERGED DATA =====")

print(
    merged_data.head()
)

#=====================================
# EDA
# =====================================

from eda import perform_eda

perform_eda(merged_data)

# =====================================
# PREPROCESSING
# =====================================

from preprocessing import preprocess_data

merged_data = preprocess_data(merged_data)

# =====================================
# ANALYTICS
# =====================================

from analytics import perform_analytics

perform_analytics(merged_data)

# =====================================
# VISUALIZATION
# =====================================

from visualization import (
    internet_visual,
    enrollment_visual,
    heatmap_visual
)

internet_visual(merged_data)

enrollment_visual(merged_data)

heatmap_visual(merged_data)

# =====================================
#powerbi

merged_data.to_csv(
    "education_final_dataset.csv",
    index=False
)

print("\nDataset exported successfully!")
