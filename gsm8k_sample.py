# from openai import OpenAI
# client = OpenAI()
#
# response = client.responses.create(
#     model="gpt-4.1",
#     input="Write a one-sentence bedtime story about a unicorn."
# )
#
# print(response.output_text)

"""The py is used to randomly select questions in the GSM8K dataset for evaluating the reasoning ability of LLMs"""
import json
import random
# import pandas as pd


def load_and_sample_jsonl(file_path, sample_size=100):
    """Load a .jsonl file and return random samples"""
    # Read all lines
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Randomly sample lines
    sampled_lines = random.sample(lines, min(sample_size, len(lines)))

    # Parse JSON from sampled lines
    samples = [json.loads(line) for line in sampled_lines]

    return samples

if __name__ == '__main__':
    sampled_data = load_and_sample_jsonl("D:/Leeds/Modules/Data Mining/Assessment/datasets/grade-school-math-master/grade_school_math/data/train.jsonl", sample_size=50)
    # print(sampled_data[0])
    data = []
    for item in sampled_data:
        final_answer = item['answer'].split('####')[-1].strip()
        data.append({
            'question': item['question'],
            'answer': final_answer  # Only keeping the final answer
        })

    # Convert to DataFrame and save
    df = pd.DataFrame(data)
    df.to_csv('GSM8K_sample.csv', index=False)