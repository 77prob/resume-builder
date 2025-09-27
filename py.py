import io
import base64
from flask import Flask, render_template, request, send_file
from xhtml2pdf import pisa

app = Flask(__name__)  # Must be defined first

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/form")
def form():
    return render_template("form.html")

@app.route("/generate", methods=["POST"])
def generate():
    # 1️⃣ Get form data
    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    education = request.form.get("education")
    skills = request.form.get("skills")
    experience = request.form.get("experience")

    # 2️⃣ Handle uploaded photo (optional)
    photo_file = request.files.get("photo")
    photo_data = ""
    if photo_file:
        photo_data = base64.b64encode(photo_file.read()).decode('utf-8')

    # 3️⃣ Render HTML for PDF
    rendered = render_template("resume_template.html",
                               name=name,
                               email=email,
                               phone=phone,
                               education=education,
                               skills=skills,
                               experience=experience,
                               photo_data=photo_data)

    # 4️⃣ Create PDF in memory
    pdf = io.BytesIO()
    pisa_status = pisa.CreatePDF(rendered, dest=pdf)

    if pisa_status.err:
        return "Error generating PDF"

    pdf.seek(0)  # move to the start

    # 5️⃣ Send PDF as download
    return send_file(pdf, mimetype='application/pdf', download_name=f"{name}_Resume.pdf")

if __name__ == "__main__":
    app.run(debug=True)
