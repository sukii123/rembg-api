from fastapi import FastAPI, UploadFile, File
from fastapi.responses import Response
from rembg import remove

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/remove-bg")
async def remove_bg(image_file: UploadFile = File(...)):
    input_bytes = await image_file.read()
    output_bytes = remove(input_bytes)

    return Response(
        content=output_bytes,
        media_type="image/png"
    )