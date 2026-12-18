from contextlib import asynccontextmanager
from fastapi import FastAPI, UploadFile, Request
from fastapi.responses import FileResponse
import asyncio
from pathlib import Path
import torch
from torchvision.transforms import v2
from model.inference import prediction
from model.architecture import ResNet18

import torch, torchvision



# lifespan context manager
@asynccontextmanager
async def lifespan(app:FastAPI):

    print(torch.__version__)
    print(torchvision.__version__)

    model = ResNet18()

    BASE_DIR = Path(__file__).resolve().parent # C:\Users\SHUBHAM\Desktop\server
    WEIGHTS_PATH = BASE_DIR / "model" / "resnet18_weights.pth"

    model.load_state_dict(torch.load(WEIGHTS_PATH, map_location='cpu', weights_only=True))
    model.to('cpu')
    model.eval() # set model in eval mode

    transform = v2.Compose([
    v2.Resize(size=(32, 32)),
    v2.ToImage(),
    v2.ToDtype(torch.float32, scale=True),
    v2.Normalize(mean=( 0.4914, 0.4822, 0.4465 ), std=(0.2470, 0.2435, 0.2616))
    ])

    classes = ['airplane', 'automobile', 'bird', 'cat', 'deer', 'dog', 'frog', 'horse', 'ship', 'truck']

    app.state.BASE_DIR = BASE_DIR
    app.state.model = model
    app.state.transform = transform
    app.state.classes = classes

    yield

    app.state.BASE_DIR = None
    app.state.model = None
    app.state.transform = None
    app.state.classes = None


app = FastAPI(lifespan=lifespan)

@app.get('/')
def read_index(request:Request):
    return FileResponse(request.app.state.BASE_DIR / "index.html")

@app.get('/health')
def get_health():
    return {"status": "ok"}


@app.post("/predict")
async def predict_class(file:UploadFile, request:Request):

    # file is UploadFile instance. And it supports async read() which internally executes self.file.read() in external threadpool. And it is async function so, it returns coroutine. And coroutines are awaitable. So, we can use await to it. So,event loop is free to perform other tasks
    raw_bytes = await file.read()
    # print(type(raw_bytes)) -> <class 'bytes'>
    # raw_bytes = b"\xff\xd8\xff.....

    return await asyncio.to_thread(prediction, 
                                    raw_bytes, 
                                    request.app.state.model, 
                                    request.app.state.transform, 
                                    request.app.state.classes)


    # return { "predictions": [ { "label": file.filename, "confidence": 0.93 } ] }