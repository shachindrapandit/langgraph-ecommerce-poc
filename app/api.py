from fastapi import FastAPI, UploadFile, Form
import base64

from app.main import run

app = FastAPI()

def encode_image(upload_file):
    import base64

    content = upload_file.file.read()
    encoded = base64.b64encode(content).decode("utf-8")

    mime_type = upload_file.content_type

    # fallback
    if not mime_type:
        mime_type = "image/jpeg"

    return encoded, mime_type

@app.post("/analyze")
async def analyze(file: UploadFile, text: str = Form(...)):
    try:
        image_base64, mime_type = encode_image(file)

        image_data_url = f"data:{mime_type};base64,{image_base64}"

        result = run(image_data_url, text)

        return result

    except Exception as e:
        return {"error": str(e)}