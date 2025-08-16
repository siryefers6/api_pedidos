from fastapi import FastAPI, Request, File, UploadFile, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import aiofiles
import os

templates = Jinja2Templates(directory="app/templates")

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def read_index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"request": request, "mensaje": "Hello world!"})

@app.get("/source1", response_class=HTMLResponse)
async def get_source1(request: Request):
    return templates.TemplateResponse(request, "source1.html", {"request": request})

@app.get("/source2", response_class=HTMLResponse)
async def get_source2(request: Request):
    return templates.TemplateResponse(request, "source2.html", {"request": request})

@app.post('/upload_video')
async def subir_video(file: UploadFile = File(...), nombre: str = Form(...)):
    os.makedirs("uploads/videos", exist_ok=True)
    if nombre == 'yeferson':
        path_archivo = f"uploads/videos/{nombre}_{file.filename}"
    elif nombre == 'harold':
        path_archivo = f"uploads/videos2/{nombre}_{file.filename}"

    async with aiofiles.open(path_archivo, "wb") as f:
        content = await file.read()
        await f.write(content)
    return {'mensaje': 'Video guardado', 'archivo': path_archivo}
