from transformers import pipeline

# google/gemma-3-4b-it Model using from hugging face

pipe = pipeline("image-text-to-text", model="google/gemma-3-4b-it")

messages = [
    {
        "role": "user",
        "content": [
            {"type": "image", "url": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/p-blog/candy.JPG"},
            {"type": "text", "text": "What animal is on the candy?"}
        ]
    },
]
pipe(text=messages)

# Install torch as it is not on your computer.
# Firstly this model is going to get downloaded on our machine and
#  then it will run the inference on our machine.
#  It is going to take some time to download the model.
#  After that it will run the inference and give us the output.