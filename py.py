import os
from flask import Flask, render_template, request, redirect, url_for
from xhtml2pdf import pisa
from io import BytesIO
from flask import make_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/form")
def form():
    return render_template("form.html")

@app.route("/generate", methods=["POST"])
def generate():
    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    education = request.form.get("education")
    skills = request.form.get("skills")
    experience = request.form.get("experience")

    rendered = render_template("resume_template.html",
                               name=name, email=email,
                               phone=phone,
                               education=education,
                               skills=skills,
                               experience=experience)

    pdf = BytesIO()
    pisa.CreatePDF(rendered, dest=pdf)
    pdf.seek(0)
    response = make_response(pdf.read())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'inline; filename=resume.pdf'
    return response

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
