from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from src.core.db import DatabaseManager

app = FastAPI(title="SmartLibrary Media Catalog")
db = DatabaseManager()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static for frontend if we were serving it from here, 
# but we will just check the file endpoints.

@app.get("/api/media")
def get_media(type: str = None, domain: str = None, subgenre: str = None):
    return db.get_all_media(type, domain, subgenre)

@app.get("/api/search")
def search_media(q: str):
    return db.search_media(q)

@app.get("/api/file/{media_id}")
def get_file(media_id: int):
    # Retrieve path from DB
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT path FROM Media WHERE id=?", (media_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        path = Path(row['path'])
        if path.exists():
            return FileResponse(path)
    raise HTTPException(status_code=404, detail="File not found")

@app.get("/api/cover/{media_id}")
def get_cover(media_id: int):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT cover_url FROM Media WHERE id=?", (media_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row and row['cover_url']:
        return {"url": row['cover_url']}
    return {"url": None}

from pydantic import BaseModel
from src.pipeline.runner import runner
from src.core.stats import stats

class ScanRequest(BaseModel):
    scan_path: str
    dest_path: str
    dry_run: bool

@app.post("/api/scan/start")
def start_scan(req: ScanRequest):
    success = runner.start_scan(req.scan_path, req.dest_path, req.dry_run)
    if not success:
        return {"status": "error", "message": "Scan already running"}
    return {"status": "started"}

@app.get("/api/scan/status")
def get_scan_status():
    return {
        "is_running": stats.is_running,
        "current_action": stats.current_action,
        "total": stats.total_scanned,
        "processed": stats.processed_count,
        "moved": stats.moved_count,
        "errors": stats.errors_count,
        "dirs_created": stats.dirs_created,
        "dirs_scanned": stats.dirs_scanned,
        "by_type": stats.by_type
    }

@app.post("/api/scan/stop")
def stop_scan():
    stats.is_running = False
    return {"status": "stopping"}

import subprocess

@app.post("/api/system/pick-folder")
def pick_folder():
    # PowerShell command to open folder picker with TopMost window as owner
    cmd = """
    powershell -Command "
    Add-Type -AssemblyName System.Windows.Forms;
    Add-Type -AssemblyName System.Drawing;
    $form = New-Object System.Windows.Forms.Form;
    $form.TopMost = $true;
    $form.StartPosition = 'Manual';
    $form.ShowInTaskbar = $false;
    $form.Opacity = 0;
    $form.Location = New-Object System.Drawing.Point(-10000, -10000);
    $form.Show();
    $d = New-Object System.Windows.Forms.FolderBrowserDialog;
    $d.ShowDialog($form) | Out-Null;
    $form.Close();
    $d.SelectedPath"
    """
    try:
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        
        result = subprocess.check_output(cmd, startupinfo=startupinfo, text=True)
        return {"path": result.strip()}
    except Exception as e:
        print(e)
        return {"path": ""}

# Serve frontend
# For simplicity, we just serve the static directory 'src/ui/frontend' at root
app.mount("/", StaticFiles(directory="src/ui/frontend", html=True), name="static")
