from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import numpy as np
import cv2 
import os

app = FastAPI()

@app.post("/image-dimensions")
async def get_image_dimensions(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        imagearray = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(imagearray, cv2.IMREAD_UNCHANGED)
        save_path = os.path.join(os.getcwd(), file.filename) 
        cv2.imwrite(save_path, img)
        if img is None:
            return JSONResponse(content={"error": "Invalid image"}, status_code=400)
        height, width = img.shape[:2]
        return {"w": width, "h": height}
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=420)
