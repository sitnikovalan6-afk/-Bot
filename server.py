from flask import Flask, request

app = Flask(__name__)

sites = {}
reports = {}

# 🌐 Главная страница (фикс 404 на "/")
@app.route("/")
def home():
    return "SERVER IS RUNNING ✔"

# 📦 загрузка сайта от бота
@app.route("/upload", methods=["POST"])
def upload():
    data = request.json
    sites[data["id"]] = data["html"]
    return {"ok": True}

# 🌐 открыть сайт по id
@app.route("/site/<id>")
def site(id):
    return sites.get(id, "not found")

# 📊 приём отчётов с веб-страницы
@app.route("/report", methods=["POST"])
def report():
    data = request.json
    reports[data["id"]] = data
    print("REPORT:", data)
    return {"ok": True}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)