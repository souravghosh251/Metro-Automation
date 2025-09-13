# # import pandas as pd
# # import glob

# # # Get all Excel files in the current directory (change pattern if needed)
# # excel_files = glob.glob('*.xlsx')

# # all_summaries = []

# # for file in excel_files:
# #     df = pd.read_excel(file)
# #     summary = df.groupby('Usage').agg(
# #         RU_ID=('RU ID', lambda x: x.iloc[0])  # Only pick the first RU ID for each Usage
# #     ).reset_index()
# #     summary['Source File'] = file  # Optional: remove this line if you don't want the file name
# #     all_summaries.append(summary)

# # final_summary = pd.concat(all_summaries, ignore_index=True)

# # # If you don't want the Source File column, remove it:
# # # final_summary = final_summary[['Usage', 'RU ID']]

# # final_summary.to_excel('usage_summary.xlsx', index=False)

# # print("Summary Excel file generated: usage_summary.xlsx")







# import pandas as pd
# import glob

# # Get all Excel files in the current directory (change pattern if needed)
# excel_files = glob.glob('*.xlsx')

# all_summaries = []

# for file in excel_files:
#     df = pd.read_excel(file)
#     summary = df.groupby('Usage').agg(
#         RU_ID=('RU ID', lambda x: x.iloc[0])  # Only pick the first RU ID for each Usage
#     ).reset_index()
#     summary['Source File'] = file  # Optional: remove this line if you don't want the file name
#     all_summaries.append(summary)

# final_summary = pd.concat(all_summaries, ignore_index=True)

# # If you don't want the Source File column, remove it:
# # final_summary = final_summary[['Usage', 'RU ID']]

# final_summary.to_excel('usage_summary.xlsx', index=False)

# print("Summary Excel file generated: usage_summary.xlsx")



#New Code

import pandas as pd
import glob

# Get all Excel files in the current directory (change pattern if needed)
excel_files = glob.glob('*.xlsx')

all_summaries = []

for file in excel_files:
    df = pd.read_excel(file)
    # Count blanks (NaN or empty string) in 'ICID' column (K column)
    if 'ICID' in df.columns:
        blank_icid_count = df['ICID'].isna().sum() + (df['ICID'] == '').sum()
        print(f"File: {file} | Blank ICID count: {blank_icid_count}")
    else:
        print(f"File: {file} | 'ICID' column not found.")

    summary = df.groupby('Usage').agg(
        RU_ID=('RU ID', lambda x: x.iloc[0])  # Only pick the first RU ID for each Usage
    ).reset_index()
    summary['Source File'] = file  # Optional: remove this line if you don't want the file name
    all_summaries.append(summary)

final_summary = pd.concat(all_summaries, ignore_index=True)

# If you don't want the Source File column, remove it:
# final_summary = final_summary[['Usage', 'RU ID']]

final_summary.to_excel('usage_summary.xlsx', index=False)

print("Summary Excel file generated: usage_summary.xlsx")