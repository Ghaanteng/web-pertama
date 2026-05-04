from flask import Flask, request

import os
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        nama = request.form["nama"]
        return f"""
        <h1 style="text-align:center; font-size:70px;">
        Halo {nama} 👋
        </h1>
        """

    return """
    <body style="text-align:center; margin-top:100px;">
        <h2>Masukkan Nama</h2>
        <form method="POST">
            <input type="text" name="nama">
            <br><br>
            <button type="submit">Kirim</button>
        </form>
    </body>
    """

app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

