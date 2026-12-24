import argparse
import math
import time
from collections import deque
import joblib
import numpy as np
import requests

from features import extract_window_features, filter_eeg


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="artifacts/eeg_model.joblib")
    parser.add_argument("--user-id", default="friend_a")
    parser.add_argument("--fs", type=int, default=512)
    parser.add_argument("--win-sec", type=float, default=4.0)
    parser.add_argument("--step-sec", type=float, default=1.0)
    parser.add_argument("--dashboard-url", default="http://127.0.0.1:5000/api/update")
    parser.add_argument("--mock", action="store_true")
    args = parser.parse_args()

    bundle = joblib.load(args.model)
    clf, scaler, cols = bundle["model"], bundle["scaler"], bundle["columns"]

    win_len = int(args.win_sec * args.fs)
    step_len = int(args.step_sec * args.fs)
    buf = deque(maxlen=win_len)

    t0 = time.time()
    k = 0
    while True:
        # ตัวอย่างโหมดจำลอง (ถ้าต่อพอร์ตจริงให้ดึง Raw EEG จาก serial เข้า buf)
        for _ in range(step_len):
            t = k / args.fs
            val = 120 * math.sin(2 * math.pi * 10 * t) + 50 * math.sin(2 * math.pi * 20 * t)
            buf.append(val)
            k += 1

        if len(buf) == win_len:
            arr = np.array(buf, dtype=np.float64)
            signal_ok = bool(np.max(np.abs(arr)) <= 4000)
            if signal_ok:
                filt = filter_eeg(arr, fs=args.fs)
                feat_dict = extract_window_features(filt, fs=args.fs)
                x = np.array([[feat_dict.get(c, 0.0) for c in cols]], dtype=np.float64)
                x_scaled = scaler.transform(x)
                probs = clf.predict_proba(x_scaled)[0]
                pred_idx = int(np.argmax(probs))
                emotion = "Positive" if pred_idx == 1 else "Negative"
                conf = float(probs[pred_idx])
            else:
                emotion, conf = "Poor Signal", 0.0

            payload = {
                "user_id": args.user_id,
                "timestamp": round(time.time() - t0, 2),
                "emotion": emotion,
                "confidence": round(conf, 3),
                "signal_ok": signal_ok,
            }
            print(payload)
            try:
                requests.post(args.dashboard_url, json=payload, timeout=0.5)
            except requests.RequestException:
                pass

        time.sleep(args.step_sec)


if __name__ == "__main__":
    main()