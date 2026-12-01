from flask import Flask, request, jsonify

app = Flask(__name__)


def pyramidal_number(n: int) -> int:
    if n < 0:
        raise ValueError("Параметр n не може бути від'ємним (n < 0)")
    return n * (n + 1) * (n + 2) // 6


@app.route("/", methods=["GET"])
def index():
    n_param = request.args.get("n", default="4")
    try:
        n = int(n_param)
        result = pyramidal_number(n)
        return (
            f"<h1>Виконала: Кичата Софія Володимирівна (Білет 20)</h1>"
            f"<p>Обчислення n-го пірамідального числа (Pn = 1 + 3 + 6 + 10 + ...)</p>"
            f"<p>Вхідний параметр: <b>n = {n}</b></p>"
            f"<p>Результат: <b>P({n}) = {result}</b></p>"
            f"<p><i>Передати інше значення: додайте /?n=5 до адреси</i></p>"
        ), 200
    except ValueError as e:
        return jsonify({"error": str(e), "author": "Кичата Софія Володимирівна"}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)