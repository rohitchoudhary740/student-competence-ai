from transformers import pipeline

# load summarization pipeline
model = pipeline(task="summarization", model="facebook/bart-large-cnn")

# summarize text
response = model("text to summarize", max_length=30, min_length=5)

print(response)