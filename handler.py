import runpod
import subprocess
import time
import os
import requests
import json

# Start ComfyUI in background (headless)
def start_comfyui():
    if not os.path.exists("/tmp/comfyui.pid"):
        print("Starting ComfyUI headless...")
        process = subprocess.Popen([
            "python3", "/workspace/ComfyUI/main.py",
            "--listen", "127.0.0.1",
            "--port", "8188"
        ])
        with open("/tmp/comfyui.pid", "w") as f:
            f.write(str(process.pid))
        
        # Wait for ComfyUI to be ready
        for _ in range(60):
            try:
                requests.get("http://127.0.0.1:8188/system_stats")
                print("ComfyUI is ready!")
                break
            except:
                time.sleep(1)

def handler(job):
    """Run ComfyUI workflow via API"""
    start_comfyui()
    
    workflow = job["input"].get("workflow")
    
    # Queue workflow via ComfyUI API
    response = requests.post("http://127.0.0.1:8188/prompt", json={
        "prompt": workflow
    })
    
    prompt_id = response.json()["prompt_id"]
    
    # Poll for result
    while True:
        history = requests.get(f"http://127.0.0.1:8188/history/{prompt_id}").json()
        if prompt_id in history:
            status = history[prompt_id]["status"]
            if status["completed"]:
                return {"output": history[prompt_id]}
        time.sleep(1)

runpod.serverless.start({"handler": handler})
