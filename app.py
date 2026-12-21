from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "message": "نبض بورس در حال اجراست"
    })

@app.get("/api/market-data")
def market_data():
    return jsonify({
        "available": False,
        "message": "اتصال به منبع داده تاریخی بازار هنوز پیکربندی نشده است.",
        "data": []
    }), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
