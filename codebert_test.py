from transformers import pipeline

repair_pipe = pipeline("text2text-generation", model="Salesforce/codet5-base")

code_to_fix = "def add(a, b): retrn a + b"  # buggy code input
result = repair_pipe("fix: " + code_to_fix)  # Model processes input

print("Original Code:", code_to_fix)
print("Fixed Code:", result[0]['generated_text'])
print(result[0]['generated_text'])  # Prints the fixed version of the input code


