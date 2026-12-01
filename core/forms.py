
from django import forms


class StudentPredictionForm(forms.Form):

    # Numerical features

    age = forms.IntegerField(
        label="Student's Age",
        min_value=1,
        max_value=100
    )

    annual_family_income_inr = forms.FloatField(
        label="Annual Family Income (INR)",
        min_value=0
    )

    distance_to_school_km = forms.FloatField(
        label="Distance to School (KM)",
        min_value=0
    )

    attendance_rate_pct = forms.FloatField(
        label="Attendance Rate (%)",
        min_value=0,
        max_value=100
    )

    study_hours_per_week = forms.FloatField(
        label="Study Hours Per Week",
        min_value=0
    )

    previous_year_grade_pct = forms.FloatField(
        label="Previous Year Grade (%)",
        min_value=0,
        max_value=100
    )

    # Categorical features

    gender = forms.ChoiceField(
        choices=[
            ("Female", "Female"),
            ("Male", "Male"),
            ("Other", "Other"),
        ]
    )

    family_size = forms.TypedChoiceField(
        choices=[(i, str(i)) for i in range(2, 11)],
        coerce=int,
        label="Family Size"
    )

    single_parent_household = forms.TypedChoiceField(
        choices=[
            (0, "No"),
            (1, "Yes"),
        ],
        coerce=int,
        label="Single Parent Household"
    )

    school_type = forms.ChoiceField(
        choices=[
            ("Government", "Government"),
            ("Government-Aided", "Government-Aided"),
            ("Private-Unaided", "Private-Unaided"),
        ]
    )

    residence_type = forms.ChoiceField(
        choices=[
            ("Rural", "Rural"),
            ("Semi-Urban", "Semi-Urban"),
            ("Urban", "Urban"),
        ]
    )

    scholarship_status = forms.ChoiceField(
        choices=[
            ("Full", "Full Scholarship"),
            ("No Scholarship", "No Scholarship"),
            ("Partial", "Partial Scholarship"),
        ]
    )

    father_education_level = forms.ChoiceField(
        choices=[
            ("Bachelor's Degree", "Bachelor's Degree"),
            ("Doctorate", "Doctorate"),
            ("Higher Secondary", "Higher Secondary"),
            ("Master's Degree", "Master's Degree"),
            ("No Formal Education", "No Formal Education"),
            ("Primary", "Primary"),
            ("Secondary", "Secondary"),
        ]
    )

    mother_education_level = forms.ChoiceField(
        choices=[
            ("Bachelor's Degree", "Bachelor's Degree"),
            ("Doctorate", "Doctorate"),
            ("Higher Secondary", "Higher Secondary"),
            ("Master's Degree", "Master's Degree"),
            ("No Formal Education", "No Formal Education"),
            ("Primary", "Primary"),
            ("Secondary", "Secondary"),
        ]
    )

    father_occupation = forms.ChoiceField(
        choices=[
            ("Business / Self-Employed", "Business / Self-Employed"),
            ("Clerical / Service", "Clerical / Service"),
            ("Managerial / Executive", "Managerial / Executive"),
            ("Professional", "Professional"),
            ("Skilled Labor / Trade", "Skilled Labor / Trade"),
            ("Unemployed", "Unemployed"),
            ("Unskilled Labor", "Unskilled Labor"),
        ]
    )

    mother_occupation = forms.ChoiceField(
        choices=[
            ("Business / Self-Employed", "Business / Self-Employed"),
            ("Clerical / Service", "Clerical / Service"),
            ("Homemaker", "Homemaker"),
            ("Managerial / Executive", "Managerial / Executive"),
            ("Professional", "Professional"),
            ("Skilled Labor / Trade", "Skilled Labor / Trade"),
            ("Unemployed", "Unemployed"),
            ("Unskilled Labor", "Unskilled Labor"),
        ]
    )

    has_internet_access = forms.TypedChoiceField(
        choices=[
            (0.0, "No"),
            (1.0, "Yes"),
        ],
        coerce=float,
        label="Has Internet Access?"
    )

    has_computer_or_laptop = forms.TypedChoiceField(
        choices=[
            (0, "No"),
            (1, "Yes"),
        ],
        coerce=int,
        label="Has Computer or Laptop?"
    )

    extra_tutoring = forms.TypedChoiceField(
        choices=[
            (0, "No"),
            (1, "Yes"),
        ],
        coerce=int,
        label="Receives Extra Tutoring?"
    )

    parental_involvement_score = forms.TypedChoiceField(
        choices=[(i, str(i)) for i in range(1, 6)],
        coerce=int,
        label="Parental Involvement Score (1–5)"
    )
