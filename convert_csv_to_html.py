import pandas as pd

# Load your CSV
df = pd.read_csv("Error_records.csv")

# Write SketchEngine-compatible XML
with open("Error_records_sketch.xml", "w", encoding="utf-8") as f:
    f.write('<corpus>\n')
    for _, row in df.iterrows():
        f.write(f'<doc id="{row["ID"]}" error_type="{row["Error_type"]}" num_steps="{row["Num_steps"]}">\n')
        f.write(f'<text>{row["Question"]}</text>\n')
        f.write('</doc>\n')
    f.write('</corpus>')