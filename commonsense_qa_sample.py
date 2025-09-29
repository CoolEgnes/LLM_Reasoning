import pandas as pd
import json
import random


def process_commonsenseqa(input_file, sample_size):
    with open(input_file, 'r') as f:
        lines = f.readlines()
    # Randomly sample lines
    sampled_lines = random.sample(lines, min(sample_size, len(lines)))

    # Parse JSON from sampled lines
    samples = [json.loads(line) for line in sampled_lines]

    return samples
    #     for line in f:
    #         item = json.loads(line)
    #
    #         # Format question with choices
    #         choices = "\n".join([f"{c['label']}. {c['text']}"
    #                              for c in item['question']['choices']])
    #         full_question = (
    #             f"{item['question']['stem']}\n\n"
    #             f"Options:\n{choices}\n"
    #             f"Correct answer:"
    #         )
    #
    #         data.append({
    #             'id': item['id'],
    #             'question': full_question,
    #             'answer': item['answerKey'],  # Just the letter (A, B, etc.)
    #             'answer_text': next(c['text'] for c in item['question']['choices']
    #                                 if c['label'] == item['answerKey'])
    #         })
    #
    # df = pd.DataFrame(data)
    # df.to_csv(output_file, index=False)


if __name__ == '__main__':
    sampled_data = process_commonsenseqa(
        "D:/Leeds/Modules/Data Mining/Assessment/datasets/CommonSense QA/train_rand_split.jsonl",
        sample_size=50)

    data = []
    for item in sampled_data:
        # Format question with choices
        choices = "\n".join([f"{c['label']}. {c['text']}"
                             for c in item['question']['choices']])
        full_question = (
            f"{item['question']['stem']}\n\n"
            f"Options:\n{choices}\n"
            f"Correct answer:"
        )

        data.append({
            'id': item['id'],
            'question': full_question,
            'answer': item['answerKey'],  # Just the letter (A, B, etc.)
            'answer_text': next(c['text'] for c in item['question']['choices']
                                if c['label'] == item['answerKey'])
        })

    # Convert to DataFrame and save
    df = pd.DataFrame(data)
    df.to_csv('CommonsenseQA_sample.csv', index=False)
# # Usage
# process_commonsenseqa("D:/Leeds/Modules/Data Mining/Assessment/datasets/CommonSense QA/train_rand_split.jsonl", 'commonsenseqa_sample.csv')