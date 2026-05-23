import pandas as pd


def load_data():

    infra = pd.read_excel(
        "data/School infrastructure 2023-24.xlsx"
    )

    enroll = pd.read_excel(
        "data/Age Specific Enrolment Rate - Gender & Level of School Education 2023-24.xlsx"
    )

    return infra, enroll