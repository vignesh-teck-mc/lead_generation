from cleaner import clean_data
from exporter import export_to_excel

df = clean_data()
export_to_excel(df)

print("Lead Generation Automation Completed")