import argparse
import csv
import math
import os
import time
from datetime import datetime

try:
    import serial
except ImportError:
    serial = None


def parse_tgam_raw_stream(ser, callback, stop_flag):
    """อ่านแพ็กเก็ต Raw EEG (0x80, len=2) จาก ThinkGear Stream"""
    buf = bytearray()
    while not stop_flag["stop"]:
        chunk = ser.read(ser.in_waiting or 1)
        if not chunk:
            continue
        buf.extend(chunk)

        while len(buf) >= 4:
            if buf[0] == 0xAA and buf[1] == 0xAA:
                plen = buf[2]
                if plen == 0xAA:
                    del buf[0]
                    continue
                if len(buf) < 3 + plen + 1:
                    break
                payload = buf[3 : 3 + plen]
                checksum = buf[3 + plen]
                calc = (~sum(payload)) & 0xFF
                del buf[: 4 + plen]

                if calc == checksum:
                    i = 0
                    while i < len(payload):
                        code = payload[i]
                        i += 1
                        if code >= 0x80:
                            if i >= len(payload):
                                break
                            vlen = payload[i]
                            i += 1
                            val_bytes = payload[i : i + vlen]
                            i += vlen
                            if code == 0x80 and vlen == 2:
                                raw = int.from_bytes(val_bytes, byteorder="big", signed=True)
                                callback(raw)
                        else:
                            i += 1
            else:
                del buf[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="/dev/rfcomm0")
    parser.add_argument("--baud", type=int, default=57600)
    parser.add_argument("--subject", required=True, help="เช่น sub01, sub02")
    parser.add_argument("--emotion", required=True, choices=["Positive", "Negative"])
    parser.add_argument("--trial", type=int, default=1)
    parser.add_argument("--duration", type=int, default=60, help="วินาทีต่อเซต")
    parser.add_argument("--out-dir", default="data")
    parser.add_argument("--mock", action="store_true", help="จำลองสัญญาณ 512Hz หากยังไม่ต่อบอร์ด")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = os.path.join(args.out_dir, f"{args.subject}_{args.emotion}_{args.trial}_{ts_tag}.csv")

    rows = []
    stop_flag = {"stop": False}

    def on_raw(raw_val):
        rows.append((time.time(), args.subject, args.emotion, args.trial, raw_val))

    print(f"เริ่มเก็บ {args.subject} | {args.emotion} | trial {args.trial} ({args.duration}s)")
    start_t = time.time()

    if args.mock:
        fs = 512
        dt = 1.0 / fs
        k = 0
        while time.time() - start_t < args.duration:
            t = k * dt
            # จำลองคลื่นผสมย่าน alpha/beta + noise
            base = 120 * math.sin(2 * math.pi * 10 * t) + 60 * math.sin(2 * math.pi * 20 * t)
            if args.emotion == "Negative":
                base = 80 * math.sin(2 * math.pi * 6 * t) + 140 * math.sin(2 * math.pi * 24 * t)
            noise = 40 * math.sin(2 * math.pi * 50 * t)
            on_raw(int(base + noise))
            k += 1
            time.sleep(dt)
    else:
        if serial is None:
            raise RuntimeError("กรุณาติดตั้ง pyserial ก่อนใช้งานโหมดจริง")
        import threading

        ser = serial.Serial(args.port, args.baud, timeout=0.2)
        th = threading.Thread(target=parse_tgam_raw_stream, args=(ser, on_raw, stop_flag), daemon=True)
        th.start()
        try:
            while time.time() - start_t < args.duration:
                time.sleep(0.2)
        finally:
            stop_flag["stop"] = True
            ser.close()

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "subject_id", "emotion", "trial_id", "raw_eeg"])
        writer.writerows(rows)

    print(f"บันทึกเสร็จ: {out_path} ({len(rows)} samples)")


if __name__ == "__main__":
    main()