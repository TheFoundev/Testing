from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name or len(name) > 80:
            message = "Enter a name between 1 and 80 characters."
        else:
            message = f"Hello {name}, welcome to the Kubernetes demo application."
    return render_template("index.html", message=message)


@app.get("/healthz")
def health():
    """Liveness/readiness endpoint for the stateless demo service."""
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
