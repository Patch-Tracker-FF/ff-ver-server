from flask import Flask, jsonify, request, Response

app = Flask(__name__)

SAMPLE_CONFIG = r'''{"code":0,"is_server_open":true,"latest_release_version":"OB42","remote_version":"1.102.4","server_url":""}'''

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "service": "test-api"}), 200

@app.route("/ver.php", methods=["GET", "POST"])
def ver_php():
    return Response(
        response=SAMPLE_CONFIG,
        status=200,
        mimetype="application/json",
        headers={"Content-Type": "application/json; charset=utf-8"}
    )

@app.route("/test-login", methods=["POST", "GET"])
def test_login():
    payload = request.get_json(silent=True) or {}
    return jsonify({
        "status": "mock_ok",
        "received_user": payload.get("username", "guest")
    }), 200
