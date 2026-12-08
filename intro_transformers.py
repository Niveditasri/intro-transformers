from transformers import AutoTokenizer, pipeline

def create_simple_llm():
    # Load a pre-trained model and tokenizer from Hugging Face
    model_name = "gpt2"  # You can change this to any other model available on Hugging Face
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = pipeline("text-generation", model=model_name, tokenizer=tokenizer)

    return model

generator = create_simple_llm()
prompt = "Once upon a time in a land far away,"

# Generate text based on the prompt
generated_text = generator(prompt, max_length=100, num_return_sequences=1)
print(generated_text[0]['generated_text'])




