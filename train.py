from ultralytics import YOLO

# Load model
model = YOLO('yolov8n.pt')

# Train
results = model.train(
    data='data.yaml',
    epochs=300,
    imgsz=640,
    batch=16,
    name='traffic_detection'
)

# Export
model.export(format='onnx')