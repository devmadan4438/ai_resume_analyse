# services/summarizer.py

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("facebook/bart-large-cnn")
model = AutoModelForSeq2SeqLM.from_pretrained("facebook/bart-large-cnn")

def summarize_text(text: str):
    inputs = tokenizer(text[:1000], return_tensors="pt", truncation=True)
    outputs = model.generate(**inputs, max_length=130, min_length=30)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)