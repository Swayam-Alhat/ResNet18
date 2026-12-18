import io
from PIL import Image
import torch
from model.architecture import ResNet18


def prediction(raw_bytes: bytes, model: ResNet18, transform, classes: list[str]): 

    image = Image.open(io.BytesIO(raw_bytes)).convert("RGB")

    image = transform(image)
    image = image.unsqueeze(0) # adds batch dim of size=1 at 0th index so it works properly with model

    # forward pass
    with torch.inference_mode():
        logits = model(image)
        probs = torch.softmax(logits, dim=1)
        # conf, pred_label = probs.max(dim=1) <- to return 1 prediction value
        top_probs, top_idxs = torch.topk(probs, k=3, dim=1) # <- to send 3 prediction value

        # print(f"class: {classes[pred_label.item()]} , Confidence: {conf.item():.2%} , raw: {conf.item()}")

        return { "predictions": [ {"label": classes[i], "confidence": p}
            for p, i in zip(top_probs[0].tolist(), top_idxs[0].tolist()) ] }

