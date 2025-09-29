# Improve the Reasoning Ability of LLMs
This is the code repository of the project for the Data Mining Module: Improve the Reasoning Ability of LLMs  
In this project, we test three strategies: Long CoT (Chain of Thought), Knowledge Augmented CoT and Problem Decomposition, utilising the GSM8K, CommonSense QA and AI2 Reasoning Challenge (ARC) datasets to test the reasoning ability of common LLMs, including ChatGPT, DeepSeek and Copilot, on mathematical questions, common-sense reasoning questions and abstract reasoning questions.  

The result of the project is summarised below:  
<img width="1146" height="233" alt="Result" src="./Result.png" />  
As shown in the image, after implementing the strategies, the accuracies of the LLMs are improved by 7.33%, 2% and 3.34%.  

## Summary
- [Prerequisites](#prerequisites)
- [Dataset](#dataset)
- [Report](#report)
- [Result](#result)

## Prerequisites
- Python 3.12.3  
- CUDA 12.1
- Pytorch 2.5

## Datasets  
This project utilises three datasets:  
GSM8K: A dataset released by OpenAI, which consists of 8,500 mathematical problems for primary school students. These problems require 2 to 8 procedures to get the solutions.  
CommonSense QA: This dataset is developed to advance the research on the common-sense question answering (QA) task. Consists of more than 12,000 questions; this dataset is famous for its complicated and various common-sense reasoning questions, making it challenging for many LLMs.   
AI2 Reasoning Challenge (ARC): The ARC dataset consists of 7,787 grade-school science exam questions drawn from a variety of sources, including science questions, provided under license by a research partner affiliated with AI2.  

## Report
The report for this project can be found at HandanZhang.pdf. Starting from the research hypothesis, the report introduces the objectives, background, pilot study and methodology in detail. The pilot study includes some examples evaluated in this project, and analyses the effect of different strategies.  

## Result  
The result of this project is summarised below. After implementing the three strategies mentioned above, the accuracies of the LLMs are improved by 7.33%, 2% and 3.34%.  
<img width="1146" height="233" alt="Result" src="./Result.png" />
