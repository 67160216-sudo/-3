from collections import deque
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
STATE = {}
HISTORY = {}

HTML = """
<!doctype html>
<html lang="th">
<head>
  <meta charset="utf-8" />
  <title>Friend EEG Mood Dashboard</title>
  <style>
    body { font-family: sans-serif; background: #111827; color: #f9fafb; padding: 24px; }
    .card { background: #1f2937; border-radius: 12px; padding: 20px; max-width: 520px; margin-bottom: 16px; }
    .pos { color: #34d399; font-size: 2rem; font-weight: bold; }
    .neg { color: #f87171; font-size: 2rem; font-weight: bold; }
    .warn { color: #fbbf24; font-size: 2rem; font-weight: bold; }
  </style>
</head>
<body>
  <h2>สถานะอารมณ์เพื่อน (Real-time EEG)</h2>
  <div id="cards"></div>
  <script>
    async function refresh() {
      const res = await fetch('/api/state');
      const data = await res.json();
      const wrap = document.getElementById('cards');
      wrap.innerHTML = '';
      for (const [uid, info] of Object.entries(data)) {
        const cls = !info.signal_ok ? 'warn' : (info.emotion === 'Positive' ? 'pos' : 'neg');
        wrap.innerHTML += `
          <div class="card">
            <div>ผู้ใช้: <b>${uid}</b> | เวลา: ${info.timestamp}s</div>
            <div class="${cls}">${info.emotion}</div>
            <div>ความมั่นใจ: ${(info.confidence * 100).toFixed(1)}%</div>
          </div>`;
      }
    }
    setInterval(refresh, 1000);
    refresh();
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML)


@app.route("/api/update", methods=["POST"])
def update():
    data = request.get_json(force=True)
    uid = data.get("user_id", "friend_a")
    STATE[uid] = data
    HISTORY.setdefault(uid, deque(maxlen=120)).append(data)
    return jsonify({"ok": True})


@app.route("/api/state")
def get_state():
    return jsonify(STATE)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)