Evaluating Open Source AI Models for Student Python Code Competence Analysis
Overview
This project explores the use of an open source AI model (Salesforce CodeT5) to analyze student-written Python code and provide automated feedback for high-level competence analysis. The aim is to determine whether such models can accurately detect errors, prompt conceptual understanding, and support deeper learning in an educational setting.

Task Objective
Analyze and assess student Python code using CodeT5

Generate feedback or prompts that encourage conceptual reflection

Identify and correct common mistakes (syntax, logic, completeness)

Evaluate if open source models can automate competence analysis for education

How to Run
Setup:

Install Python (3.8+ recommended)

Install required libraries:

text
pip install transformers torch
Files included:

Main code sample (e.g. codebert_test.py or Code_t5.py)

Research paper/report (PDF or docx)

(This) README.md

Usage:

Run the Python script to see outputs for example student codes:

text
python codebert_test.py
The model will print the original and “fixed” version of each input code, demonstrating feedback and competence analysis.

Example Output
text
Original: def add(a, b) return a + b
Fixed:    a, b )  def
------------------------------
Original: def add(a, b): return a - b
Fixed:    return a + b
------------------------------
Original: def add(a, b): 
Fixed:    def add(a, b): return a+b
------------------------------
Research Approach
Chose Salesforce CodeT5 for its open-source, code-focused capabilities.

Evaluated model on a diverse set of Python code samples.

Analyzed outputs to assess model strengths, limitations, and educational value.

Full research plan and findings are included in the report.

References
Hugging Face Model: CodeT5

Transformers Documentation

Assignment Brief from FOSSEE (if a specific link is needed, add your assignment PDF/Google Doc too)

Author
Rohit choudhary

For FOSSEE Python Screening Task 3

