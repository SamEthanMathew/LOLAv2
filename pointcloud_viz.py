"""Simple low-power 3D point cloud visualizer for RealSense depth. ~10 fps."""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pyrealsense2 as rs

# Downsample step (every Nth pixel) - smaller = more points, slower
STEP = 8
FPS = 10
FRAME_INTERVAL = 1.0 / FPS

print("Initializing RealSense...", flush=True)
pipeline = rs.pipeline()
config = rs.config()
config.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)

print("Starting pipeline...", flush=True)
pipeline.start(config)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d")
ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.set_title("RealSense Point Cloud (~10 fps)")

# Axis limits (meters)
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(0, 4)
plt.ion()
plt.show()

# Initial scatter - we'll update its data each frame
scatter = ax.scatter([0], [0], [0], s=1, c=[0], cmap="viridis", alpha=0.6)

try:
    frame_count = 0
    while plt.fignum_exists(fig.number):
        frames = pipeline.wait_for_frames()
        depth_frame = frames.get_depth_frame()
        if not depth_frame:
            continue

        # Get intrinsics for deprojection
        intr = depth_frame.get_profile().as_video_stream_profile().get_intrinsics()
        w, h = intr.width, intr.height

        # Build point cloud (downsampled)
        points = []
        for v in range(0, h, STEP):
            for u in range(0, w, STEP):
                d = depth_frame.get_distance(u, v)
                if 0.1 < d < 10.0:  # Valid range in meters
                    xyz = rs.rs2_deproject_pixel_to_point(intr, [u, v], d)
                    points.append(xyz)

        if not points:
            continue

        pts = np.array(points)
        scatter._offsets3d = (pts[:, 0], pts[:, 1], pts[:, 2])
        scatter.set_array(pts[:, 2])
        scatter.set_clim(pts[:, 2].min(), pts[:, 2].max())

        plt.pause(FRAME_INTERVAL)
        frame_count += 1
        if frame_count % 30 == 0:
            print(f"  {frame_count} frames...", flush=True)

except KeyboardInterrupt:
    print("\nStopped.", flush=True)
finally:
    pipeline.stop()
    plt.ioff()
    plt.show()
