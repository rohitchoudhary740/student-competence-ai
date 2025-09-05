from transformers import pipeline

# Set up the CodeT5 model for code repair
repair_pipe = pipeline("text2text-generation", model="Salesforce/codet5-base")

# List of test codes to evaluate
codes = [
    "def add(a, b): return a + b",            # correct
    "def add(a, b) return a + b",             # syntax error
    "def add(a, b): return a - b",            # logic error
    "def add(a, b):"                          # incomplete
]

# Loop through each example and analyze using the repair pipeline
for code in codes:
    result = repair_pipe("fix: " + code)
    print("Original:", code)
    print("Fixed:   ", result[0]['generated_text'])  # Note: use result[0] as output is a list
    print('-' * 30)
