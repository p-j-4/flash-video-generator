from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uuid, os

from agent import run_video_agent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("output", exist_ok=True)
os.makedirs("static", exist_ok=True)

app.mount("/output", StaticFiles(directory="output"), name="output")
app.mount("/static", StaticFiles(directory="static"), name="static")

jobs = {}

class GenerateRequest(BaseModel):
    prompt: str
    voice: str = "female_us"

def run_job(job_id: str, prompt: str, voice: str):
    try:
        jobs[job_id]["status"] = "running"
        output_path = f"output/{job_id}.mp4"
        run_video_agent(prompt, output_filename=output_path)
        jobs[job_id]["status"] = "done"
        jobs[job_id]["video_url"] = f"/output/{job_id}.mp4"
    except Exception as e:
        jobs[job_id]["status"] = "error"
        jobs[job_id]["error"] = str(e)

@app.post("/generate")
async def generate(req: GenerateRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())[:8]
    jobs[job_id] = {"status": "queued", "prompt": req.prompt}
    background_tasks.add_task(run_job, job_id, req.prompt, req.voice)
    return {"job_id": job_id}

@app.get("/status/{job_id}")
async def get_status(job_id: str):
    job = jobs.get(job_id)
    if not job:
        return {"status": "not_found"}
    return job

@app.get("/")
async def root():
    return FileResponse("static/index.html")