#!/usr/bin/env python3
"""Find where the speaker's face sits in a talking-head video, so overlays never cover it.

Usage: python face_zone.py VIDEO [--samples 16]
Prints JSON: {"width","height","duration","fps","face":[x,y,w,h],"head":[x,y,w,h],"moves":bool}
All boxes are fractions of the frame. "head" adds room for hair and chin.
Needs: pip install opencv-python-headless (uses the bundled YuNet face model if present, else OpenCV's Haar detector)
"""
import json, os, sys
import cv2

MODEL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "models", "face_detection_yunet_2023mar.onnx")


def main():
    path = sys.argv[1]
    n = int(sys.argv[sys.argv.index("--samples") + 1]) if "--samples" in sys.argv else 16
    cap = cv2.VideoCapture(path)
    W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    det = cv2.FaceDetectorYN.create(MODEL, "", (W, H), 0.7) if os.path.exists(MODEL) else None
    haar = None if det else cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    boxes = []
    for i in range(n):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(frames * (i + .5) / n))
        ok, fr = cap.read()
        if not ok:
            continue
        if det is not None:
            det.setInputSize((fr.shape[1], fr.shape[0]))
            _, f = det.detect(fr)
        else:  # no bundled model (e.g. Gemini upload): OpenCV's built-in Haar detector
            r = haar.detectMultiScale(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), 1.1, 5, minSize=(int(W * .08), int(W * .08)))
            f = [list(b) for b in r] if len(r) else None
        if f is not None and len(f):
            x, y, w, h = max((r[:4] for r in f), key=lambda b: b[2] * b[3])
            boxes.append((float(x) / W, float(y) / H, float(w) / W, float(h) / H))
    if not boxes:
        print(json.dumps({"width": W, "height": H, "duration": frames / fps, "fps": fps, "face": None,
                          "note": "no face found; pass a face box by hand in the plan"}))
        return
    med = lambda k: sorted(b[k] for b in boxes)[len(boxes) // 2]
    face = [round(med(k), 4) for k in range(4)]
    # union of all detections, so a speaker who moves stays protected
    ux0, uy0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
    ux1, uy1 = max(b[0] + b[2] for b in boxes), max(b[1] + b[3] for b in boxes)
    x0, y0 = max(0, ux0 - face[2] * .12), max(0, uy0 - face[3] * .55)
    x1, y1 = min(1, ux1 + face[2] * .12), min(1, uy1 + face[3] * .2)
    head = [round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4)]
    moves = (ux1 - ux0) > face[2] * 1.6 or (uy1 - uy0) > face[3] * 1.6
    print(json.dumps({"width": W, "height": H, "duration": round(frames / fps, 3), "fps": round(fps, 3),
                      "face": face, "head": head, "moves": bool(moves), "found_in": f"{len(boxes)}/{n} frames"}))


if __name__ == "__main__":
    main()
