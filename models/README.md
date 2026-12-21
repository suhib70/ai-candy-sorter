# models/

Trained model files live here: `.pt` (PyTorch weights from training),
`.onnx` (exported model) and `.hef` (compiled for the Hailo-8L NPU).

Git ignores these files because they are large binaries. Each released
model will be attached to a GitHub Release instead, with a note of the
dataset version and the test-set mAP it scored (Phase 5 and Phase 6).
