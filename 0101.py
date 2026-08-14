import cv2
import torch
import numpy as np
import open3d as o3d
import matplotlib.pyplot as plt

# 1. Load the AI Model (MiDaS)
model_type = "DPT_Large" 
midas = torch.hub.load("intel-isl/MiDaS", model_type)
device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
midas.to(device).eval()

# 2. Load and Preprocess your Mountain Image
img = cv2.imread('mountain.jpg')
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
transform = torch.hub.load("intel-isl/MiDaS", "transforms").dpt_transform

input_batch = transform(img_rgb).to(device)

# 3. Predict Depth
with torch.no_grad():
    prediction = midas(input_batch)
    prediction = torch.nn.functional.interpolate(
        prediction.unsqueeze(1),
        size=img.shape[:2],
        mode="bicubic",
        align_corners=False,
    ).squeeze()

depth_map = prediction.cpu().numpy()

# 4. Create 3D Point Cloud using Open3D
# Normalize depth for visualization
depth_o3d = o3d.geometry.Image((depth_map / np.max(depth_map) * 255).astype(np.uint8))
color_o3d = o3d.geometry.Image(img_rgb)

rgbd_image = o3d.geometry.RGBDImage.create_from_color_and_depth(
    color_o3d, depth_o3d, convert_rgb_to_intensity=False)

# Define a virtual camera to view the 3D mountain
pcd = o3d.geometry.PointCloud.create_from_rgbd_image(
    rgbd_image,
    o3d.camera.PinholeCameraIntrinsic(
        o3d.camera.PinholeCameraIntrinsicParameters.PrimeSenseDefault))

# 5. Flip and Visualize
pcd.transform([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]])
o3d.visualization.draw_geometries([pcd])