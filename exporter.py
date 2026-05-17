def export_to_excel(df):

    df.to_excel("cleaned_leads.xlsx", index=False)

    print("Excel file exported successfully")