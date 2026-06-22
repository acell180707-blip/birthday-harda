from flask import Flask, render_template, request, jsonify, session
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# ============================
# GANTI SESUAI KEINGINAN KAMU
# ============================
SECRET_PASSWORD = "01072007"        # Password brankas
BIRTHDAY_GIRL_NAME = "HARDAA:3"       # Nama cewe kamu
YOUR_NAME = "Acell"                  # Nama kamu
BIRTHDAY_MESSAGE = "Mbak Harda udah 19 tahun aja loh ya, bentar lagi jadi tante-tanTe 20 tahun jirr wkwk. Semoga di umur kamu yang makin ga muda ini, kamu selalu bahagia, sehat selalu, diberikan banyak job biar banyak uang dan yang pasti ga stress menghadapi coolyeah wkwk. 💕"

# Daftar foto — taruh foto di folder static/images/
# Format: {"src": "nama_file.jpg", "caption": "Judul foto", "message": "Kata-kata khusus untuk foto ini"}
PHOTOS = [
    {
        "src": "photo1.jpeg",
        "caption": "foto masterpiece",
        "message": "Actually gw udah dikit bgt nyimpen foto-foto lu, so aku tampilin fotomu yang mudah gw akses aja wkwk. 💕"
    },
    {
        "src": "photo2.jpeg",
        "caption": "hoodie hytam terbaik",
        "message": "jyujyurr di foto ini pas gw liat lu mantep bgt si, beuhh pokoknyaa. 🌸"
    },
    {
        "src": "photo3.jpeg",
        "caption": "sok iye jirr",
        "message": "this one masih inget bgtt pernah lu post di sg, ya taulah kenapa gw save wkwk. ✨"
    },
    {
        "src": "photo4.jpeg",
        "caption": "Tadi hytam sekarang putih",
        "message": "Ya gimana ya brokk, hoodie hytam aja mantaff apalagi putih yekann. 🌈"
    },
    {
        "src": "photo5.jpeg",
        "caption": "Harda mode ukhti loh ya",
        "message": "Masih inget bgtt ni foto lu take pas lebarann, reminder ini kalo kamu pake jilbab juga cakepppp. 💖"
    },
    {
        "src": "photo6.jpeg",
        "caption": "detik-detik sebelum kader",
        "message": "Kapan lagi ni orang di kader, mana soker lagi apalah"
    },
]
# ============================

@app.route("/")
def index():
    return render_template("index.html",
        name=BIRTHDAY_GIRL_NAME,
        your_name=YOUR_NAME,
        message=BIRTHDAY_MESSAGE,
        photos=PHOTOS
    )

@app.route("/unlock", methods=["POST"])
def unlock():
    data = request.get_json()
    password = data.get("password", "")
    if password == SECRET_PASSWORD:
        session["unlocked"] = True
        return jsonify({"success": True})
    return jsonify({"success": False, "error": "salah jir, masukin yang bener 💔"})

@app.route("/check")
def check():
    return jsonify({"unlocked": session.get("unlocked", False)})

if __name__ == "__main__":
    app.run(debug=True, port=5000)











