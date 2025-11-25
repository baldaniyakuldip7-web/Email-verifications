
from flask import Flask, request, jsonify, render_template_string
import re, smtplib

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Email Verifier</title>
<style>
body { font-family: Arial; margin: 40px; }
input { padding: 8px; width: 250px; }
button { padding: 8px 16px; }
p { font-size: 20px; }
</style>
</head>
<body>
<h2>Simple Email Verification</h2>
<form method="post" action="/verify">
  <input name="email" placeholder="email@example.com" required/>
  <button type="submit">Verify</button>
</form>
<p>{{ result }}</p>
</body>
</html>
"""

def is_valid_format(email):
    return re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", email)

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML, result="")

@app.route("/verify", methods=["POST"])
def verify():
    email = request.form.get("email","").strip()
    if not is_valid_format(email):
        return render_template_string(HTML, result="Invalid (Bad format)")

    domain = email.split("@")[-1]
    try:
        smtp_host = "smtp." + domain
        s = smtplib.SMTP(smtp_host, timeout=5)
        s.quit()
        return render_template_string(HTML, result="Valid (SMTP OK)")
    except:
        return render_template_string(HTML, result="Invalid (SMTP failed)")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
