import torch
import torch.nn.functional as F
from transformers import XLMRobertaTokenizerFast, XLMRobertaForSequenceClassification
from modules.config import DEVICE, MODEL_PATH, MAX_LEN


# load model and tokenizer
def load_model():
    tokenizer = XLMRobertaTokenizerFast.from_pretrained("xlm-roberta-base")

    model = XLMRobertaForSequenceClassification.from_pretrained(
        "xlm-roberta-base",
        num_labels=2
    )

    model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
    model.to(DEVICE)
    model.eval()

    return tokenizer, model


# function to classify text and return label, logits, and probabilities
def classify_text(tokenizer, model, text):
    inputs = tokenizer(
        text,
        truncation=True,
        padding="max_length",
        max_length=MAX_LEN,
        return_tensors="pt"
    )

    inputs = {k: v.to(DEVICE) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    probs = F.softmax(logits, dim=1)
    pred = torch.argmax(probs, dim=1).item()
    label = "✅ IKLAN JUDI ONLINE" if pred == 1 else "❌ IKLAN NON-JUDI ONLINE"
    
    return label, logits.cpu(), probs.cpu()