import openpyxl

# Create new Excel workbook
workbook = openpyxl.Workbook()

# Select active sheet
sheet = workbook.active
sheet.title = "Companies Deals"

# Create headers
sheet.append([
    "Company",
    "Deal Amount",
    "Country",
    "Stage",
    "Focus",
    "Investors"
])

# Example data
sheet.append([
    "OpenAI",
    10000000,
    "USA",
    "Growth",
    "Artificial Intelligence",
    "Microsoft"
])

sheet.append([
    "DeepMind",
    5000000,
    "UK",
    "Acquired",
    "AI Research",
    "Google"
])

sheet.append([
    "Mistral AI",
    7000000,
    "France",
    "Series A",
    "Generative AI",
    "Andreessen Horowitz"
])

# Save Excel file
workbook.save("companies_deals.xlsx")

print("Excel file created successfully!")