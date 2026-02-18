# LOLAv2

RealSense depth camera tools and 3D point cloud visualizer for Intel RealSense cameras (tested with L515).

## Prerequisites

### Hardware
- **Intel RealSense camera** (L515, D400 series, etc.)
- USB 3.0 connection

### Software
1. **Intel RealSense SDK 2.0** (required for USB drivers)
   - Download: [Intel.RealSense.SDK-WIN10-2.56.5.9235.exe](https://github.com/IntelRealSense/librealsense/releases/download/v2.56.5/Intel.RealSense.SDK-WIN10-2.56.5.9235.exe)
   - Run the installer, then **reboot**
   - Unplug and replug the camera after reboot

2. **Python 3.10** (required for Intel RealSense L515)
   - L515 support was removed from `pyrealsense2` 2.55.1+; use Python 3.10 with `pyrealsense2==2.54.2.5684`
   - Check: `py -0` or `python --version`

---

## Installing uv

[uv](https://docs.astral.sh/uv/) is a fast Python package manager. Install it with one of these methods:

### Option A: pip
```powershell
pip install uv
```

### Option B: Standalone installer (Windows)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Then restart your terminal (or run `$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")`).

### Option C: winget
```powershell
winget install astral-sh.uv
```

Verify:
```powershell
uv --version
```

---

## Setup

### 1. Clone and enter the project
```powershell
cd LOLAv2
```

### 2. Create a virtual environment with Python 3.10
```powershell
uv venv --python 3.10
```

Activate it:
```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Windows CMD
.\.venv\Scripts\activate.bat
```

### 3. Install dependencies

With uv:
```powershell
uv sync
```
or:
```powershell
uv pip install -r requirements.txt
```

With pip (after activating the venv):
```powershell
pip install -r requirements.txt
```

---

## Project structure

| File | Description |
|------|-------------|
| `realsense_check.py` | Verify camera detection. Run this first. |
| `camstreamtest.py` | Stream depth and print center-pixel distance in meters. |
| `pointcloud_viz.py` | 3D point cloud visualizer (~10 fps, matplotlib). |
| `requirements.txt` | Python dependencies. |
| `REALSENSE_DIAGNOSTIC.md` | Troubleshooting notes (driver/API issues). |

---

## Running the scripts

Ensure the RealSense Viewer is **closed** (one app at a time can use the camera).

### Check camera detection
```powershell
python realsense_check.py
```
Expected: `Found 1 device(s)` with your camera name and serial.

### Stream depth data
```powershell
python camstreamtest.py
```
Prints center-pixel distance (meters) for 30 frames.

### 3D point cloud visualizer
```powershell
python pointcloud_viz.py
```
Opens an interactive 3D scatter plot. Press **Ctrl+C** in the terminal to stop.

Tune in `pointcloud_viz.py`:
- `STEP = 8` — smaller = more points, slower (e.g. `4` for denser cloud)
- `FPS = 10` — update rate

---

## Troubleshooting

| Issue | Action |
|-------|--------|
| `Found 0 device(s)` | Install the Intel RealSense SDK, reboot, unplug/replug camera. Close RealSense Viewer. |
| L515 not detected with Python 3.13 | Use Python 3.10 and `pyrealsense2==2.54.2.5684` (L515 support removed in 2.55+). |
| `No matching distribution found for pyrealsense2==2.54.2` | Use Python 3.10 or 3.11; no wheel for 3.12/3.13. |

See `REALSENSE_DIAGNOSTIC.md` for detailed diagnostics.

---

## Requirements summary

```
Python 3.10
pyrealsense2==2.54.2.5684
matplotlib>=3.7
numpy>=1.24
```
