
import pandas as pd


def clean_who_data(file_path):
    """
    Clean WHO child growth and malnutrition data
    for national under-five observations in Africa.

    Returns:
        clean_df: cleaned dataset
        cleaning_log: record of cleaning actions
    """

    who_df = pd.read_excel(
        file_path,
        sheet_name="Data",
        header=3
    )

    original_rows = len(who_df)

    african_codes = [
        "DZA", "AGO", "BEN", "BWA", "BFA", "BDI",
        "CPV", "CMR", "CAF", "TCD", "COM", "COG",
        "COD", "CIV", "DJI", "EGY", "GNQ", "ERI",
        "SWZ", "ETH", "GAB", "GMB", "GHA", "GIN",
        "GNB", "KEN", "LSO", "LBR", "LBY", "MDG",
        "MWI", "MLI", "MRT", "MUS", "MAR", "MOZ",
        "NAM", "NER", "NGA", "RWA", "STP", "SEN",
        "SYC", "SLE", "SOM", "ZAF", "SSD", "SDN",
        "TZA", "TGO", "TUN", "UGA", "ZMB", "ZWE"
    ]

    for col in ["AGEGROUP", "SEX", "LOCATIONTYPE"]:
        who_df[col] = (
            who_df[col]
            .astype("string")
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
        )

    africa_data = who_df[
        (who_df["AGEGROUP"] == "0. - 4.99") &
        (who_df["SEX"] == "BTSX") &
        (who_df["LOCATIONTYPE"] == "CNTRY") &
        (who_df["ISOCODE"].isin(african_codes))
    ].copy()

    columns = [
        "REFNO", "ISOCODE", "NAME_SHORT_EN", "YEAR",
        "MEAN_YEAR", "AGEGROUP", "SEX", "LOCATIONTYPE",
        "AREA", "MEDUC", "WEALTHQ", "HA_2", "WH_2", "WA_2"
    ]

    clean_df = africa_data[columns].copy()

    for col in ["HA_2", "WH_2", "WA_2"]:
        clean_df[col] = pd.to_numeric(
            clean_df[col],
            errors="coerce"
        )

    clean_df["SURVEY_DATE"] = pd.to_datetime(
        pd.to_numeric(
            clean_df["MEAN_YEAR"],
            errors="coerce"
        ).astype("Int64").astype("string") + "-01-01",
        errors="coerce"
    )

    before_duplicates = len(clean_df)
    clean_df = clean_df.drop_duplicates().copy()
    duplicates_removed = before_duplicates - len(clean_df)

    cleaning_log = pd.DataFrame({
        "Step": [
            "Filter African countries and under-five national records",
            "Standardize categorical spacing",
            "Convert malnutrition indicators to numeric",
            "Create survey year date field",
            "Remove duplicate records"
        ],
        "Cleaning_Action": [
            "Selected 54 African countries and national under-five records",
            "Removed inconsistent spaces in selected categories",
            "Converted HA_2, WH_2 and WA_2 to numeric",
            "Created SURVEY_DATE from MEAN_YEAR using January 1",
            f"Removed {duplicates_removed} duplicate records"
        ]
    })

    print("Original rows:", original_rows)
    print("Cleaned rows:", len(clean_df))
    print("Countries:", clean_df["ISOCODE"].nunique())

    return clean_df, cleaning_log
