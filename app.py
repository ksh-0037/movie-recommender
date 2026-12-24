from flask import Flask, request, jsonify, render_template
from recommend import recommend

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/recommend")
def api_recommend():
    name = request.args.get("movie", "").strip()
    if not name:
        return jsonify({"error": "Please enter a movie name"}), 400

    data = recommend(name)
    if data is None:
        return jsonify({"error": "Movie not found"}), 404
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)