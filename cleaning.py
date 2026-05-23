def clean_data(infra, enroll):

    # Select required columns

    infra_selected = infra[[

        'India/State/UT',
        'Total Schools',
        'Electricity',
        'Internet Facility',
        'Computer Facility',
        'Drinking Water',
        "Girls' Toilet",
        "Boys' Toilet",
        'Playground',
        'Digital Library'

    ]]


    enroll_selected = enroll[[

        'India/State/UT',

        'Age-Specific Enrolment Rate (ASER) - Age 6-10 years - Total',

        'Age-Specific Enrolment Rate (ASER) - Age 11-13 years - Total',

        'Age-Specific Enrolment Rate (ASER) - Age 14-15 years - Total',

        'Age-Specific Enrolment Rate (ASER) - Age 16-17 years - Total'

    ]]


    # Remove India total row

    infra_selected = infra_selected[
        infra_selected['India/State/UT']!='India'
    ]

    enroll_selected = enroll_selected[
        enroll_selected['India/State/UT']!='India'
    ]


    # Reset index

    infra_selected.reset_index(
        drop=True,
        inplace=True
    )

    enroll_selected.reset_index(
        drop=True,
        inplace=True
    )


    # Rename columns

    infra_selected.rename(columns={

        'India/State/UT':'State_UT',

        'Total Schools':'Total_Schools',

        'Internet Facility':'Internet',

        'Computer Facility':'Computers',

        'Drinking Water':'Drinking_Water',

        "Girls' Toilet":'Girls_Toilet',

        "Boys' Toilet":'Boys_Toilet',

        'Digital Library':'Digital_Library'

    }, inplace=True)


    enroll_selected.rename(columns={

        'India/State/UT':'State_UT',

        'Age-Specific Enrolment Rate (ASER) - Age 6-10 years - Total':
        'Enroll_6_10',

        'Age-Specific Enrolment Rate (ASER) - Age 11-13 years - Total':
        'Enroll_11_13',

        'Age-Specific Enrolment Rate (ASER) - Age 14-15 years - Total':
        'Enroll_14_15',

        'Age-Specific Enrolment Rate (ASER) - Age 16-17 years - Total':
        'Enroll_16_17'

    }, inplace=True)

    return infra_selected, enroll_selected