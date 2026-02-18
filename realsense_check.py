"""Quick RealSense device check - run this first to see if your camera is detected."""
import pyrealsense2 as rs

print("Checking for RealSense devices...", flush=True)
ctx = rs.context()
devices = ctx.query_devices()
print(f"Found {len(devices)} device(s)", flush=True)

for i, dev in enumerate(devices):
    print(f"\n  Device {i}: {dev.get_info(rs.camera_info.name)}", flush=True)
    print(f"    Serial: {dev.get_info(rs.camera_info.serial_number)}", flush=True)
    print(f"    USB:    {dev.get_info(rs.camera_info.usb_type_descriptor)}", flush=True)

if len(devices) == 0:
    print("\nNo RealSense cameras found. Check:", flush=True)
    print("  - Is the camera plugged in via USB?", flush=True)
    print("  - Try a different USB port (USB 3.0 recommended)", flush=True)
    print("  - Is the Intel RealSense driver installed?", flush=True)
else:
    print("\nCamera detected! Try running camstreamtest.py", flush=True)
