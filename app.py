"""
웹에서 이용하는 뉴스 요약 챗봇
- 브라우저에서 주제 입력 → 뉴스 10건 검색·요약(제미나이 사용 시) 후 표시
- HTML은 static/index.html 단일 파일로 제공
"""
import os
from dataclasses import asdict

from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_from_directory

load_dotenv()

# main 모듈의 get_news_summarized 사용 (dotenv 로드 후)
from main import get_news_summarized

app = Flask(__name__, static_folder="static", static_url_path="")


@app.after_request
def add_cors(response):
    """다른 출처(file://, 다른 도메인)에서 API 호출 가능하도록 CORS 허용"""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/status")
def api_status():
    return jsonify({"gemini_enabled": bool(os.getenv("GEMINI_API_KEY"))})


@app.route("/api/news", methods=["GET", "POST"])
def api_news():
    topic = request.args.get("topic", "").strip() or request.form.get("topic", "").strip()
    topic = topic if topic else None
    try:
        news_list = get_news_summarized(topic)
        return jsonify({
            "ok": True,
            "topic": topic or "",
            "news": [asdict(n) for n in news_list],
        })
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
