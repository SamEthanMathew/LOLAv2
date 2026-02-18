import sys
import pyrealsense2 as rs

print("Initializing RealSense...", flush=True)
pipeline = rs.pipeline()
config = rs.config()
config.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)

print("Starting pipeline (connect camera if prompted)...", flush=True)
pipeline.start(config)
print("Pipeline started! Capturing frames...", flush=True)

try:
    for i in range(30):
        frames = pipeline.wait_for_frames()
        depth = frames.get_depth_frame()
        if not depth:
            continue
        dist = depth.get_distance(320, 240)  # meters at center pixel
        print(i, "center distance (m):", dist, flush=True)
finally:
    pipeline.stop()
print("Done.", flush=True)
