from flask import Flask, request, send_file, render_template
from PyPDF2 import PdfMerger
from io import BytesIO
import uuid

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        files = request.files.getlist("pdfs")

        # ✅ SAFETY CHECK: only allow PDFs
        if not files:
            return render_template("index.html", message="No files selected!")

        for f in files:
            if not f.filename.lower().endswith(".pdf"):
                return render_template("index.html", message="Only PDF files are allowed!")

        merger = PdfMerger()
        for f in files:
            merger.append(f)

        merged_pdf = BytesIO()
        merger.write(merged_pdf)
        merger.close()
        merged_pdf.seek(0)

        filename = f"merged_{uuid.uuid4().hex}.pdf"

        return send_file(
            merged_pdf,
            download_name=filename,
            as_attachment=True,
            mimetype="application/pdf"
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
