# import pandas as pd
# import pyarrow.parquet as pq
# import random
#
#
# pd.set_option('display.max_rows', 100000)
# pd.set_option('display.max_columns', 100000)
# # 1. Read the Parquet file (memory-efficient for large files)
# def sample_parquet_to_csv(input_path, output_path, sample_size=50):
#     # Method 1: Fast sampling using PyArrow (best for huge files)
#     try:
#         # Get total rows without loading full file
#         parquet_file = pq.ParquetFile(input_path)
#         total_rows = parquet_file.metadata.num_rows
#
#         # Generate random row indices
#         random_indices = set()
#         while len(random_indices) < min(sample_size, total_rows):
#             random_indices.add(random.randint(0, total_rows - 1))
#
#         # Read only sampled rows
#         df = parquet_file.read_row_groups(
#             row_groups=[i // parquet_file.metadata.row_group(i).num_rows
#                         for i in random_indices]
#         ).to_pandas().iloc[list(random_indices)]
#
#     except Exception as e:
#         print(f"PyArrow method failed ({e}), falling back to Pandas")
#         # Method 2: Pandas fallback (for smaller files)
#         df = pd.read_parquet(input_path)
#         df = df.sample(n=min(sample_size, len(df)))
#
#     # 2. Save sampled data to CSV
#     # df.to_csv(output_path, index=False, encoding='utf-8')
#     print(f"Saved {len(df)} samples to {output_path}")
#     return df
#
#
# # Usage example
# sampled_data = sample_parquet_to_csv(
#     input_path="D:/Leeds/Modules/Data Mining/Assessment/datasets/ARC/train-00000-of-00001.parquet",
#     output_path='arc_samples.csv',
#     sample_size=50
# )
# print(sampled_data.iloc[0])

import pandas as pd
import json


def format_question(row):
    """Format question with choices without using ast"""
    try:
        # Handle both string and dict formats for choices
        if isinstance(row['choices'], str):
            # Clean the string representation
            choices_str = row['choices'].replace("'", '"').replace('array(', '').replace(')', '')
            choices = json.loads(choices_str)
        else:
            choices = row['choices']

        # Build options text
        options = "\n".join([
            f"{label}. {text}"
            for label, text in zip(choices['label'], choices['text'])
        ])

        return f"{row['question']}\n\nOptions:\n{options}\n\nCorrect answer:"

    except Exception as e:
        print(f"Error formatting question {row['id']}: {e}")
        return row['question']


# Read and sample the Parquet file
df = pd.read_parquet("D:/Leeds/Modules/Data Mining/Assessment/datasets/ARC/train-00000-of-00001.parquet").sample(n=50)

# Format questions and extract answers
formatted_data = []
for _, row in df.iterrows():
    formatted_q = format_question(row)

    # Get full answer text
    choices = row['choices']
    if isinstance(choices, str):
        choices = json.loads(choices.replace("'", '"').replace('array(', '').replace(')', ''))

    answer_text = choices['text'][list(choices['label']).index(row['answerKey'])]

    formatted_data.append({
        'id': row['id'],
        'question': formatted_q,
        'answer': row['answerKey'],
        'answer_text': answer_text
    })
print(formatted_data[0])
# Save to CSV
# pd.DataFrame(formatted_data).to_csv('ARC_sample.csv', index=False)