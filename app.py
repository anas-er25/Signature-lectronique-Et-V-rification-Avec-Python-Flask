from flask import Flask, render_template, request
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="signature_db"
)
cursor = db.cursor(dictionary=True)

with open("keys/private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

with open("keys/public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        filename = file.filename
        data = file.read()

        signature = private_key.sign(
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        sql = "INSERT INTO signatures (filename, signature) VALUES (%s, %s)"
        cursor.execute(sql, (filename, signature))
        db.commit()

        return "Fichier signé et signature stockée en base de données"

    return render_template("index.html")

@app.route("/signatures")
def signatures():
    cursor.execute(
        "SELECT id, filename, created_at FROM signatures ORDER BY created_at DESC"
    )
    signatures = cursor.fetchall()
    return render_template("signatures.html", signatures=signatures)

def get_last_signature():
    cursor.execute(
        "SELECT signature FROM signatures ORDER BY id DESC LIMIT 1"
    )
    result = cursor.fetchone()
    return result["signature"] if result else None

@app.route("/verify", methods=["GET", "POST"])
def verify():
    message = None

    if request.method == "POST":
        file = request.files["file"]
        data = file.read()
        signature = get_last_signature()

        try:
            public_key.verify(
                signature,
                data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            message = "Signature VALIDE (depuis la base de données)"
        except Exception:
            message = "Signature NON valide"

    return render_template("verify.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
