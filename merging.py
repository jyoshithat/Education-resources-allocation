import pandas as pd

def merge_data(
    infra_clean,
    enroll_clean
):

    merged_data = pd.merge(

        infra_clean,
        enroll_clean,

        on='State_UT'
    )

    return merged_data