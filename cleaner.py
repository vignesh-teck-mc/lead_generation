import pandas as pd

def generate_email(website):

    website = website.replace("www.", "")

    return f"info@{website}"


def clean_data():
    df = pd.read_csv("companies.csv")

    df = df.drop_duplicates()

    for index, row in df.iterrows():
        if pd.isna(row["Email"]):
            generated_email = generate_email(row["Website"])
            df.at[index, "Email"] = generated_email

    df = df.fillna("Not Available")

    return df