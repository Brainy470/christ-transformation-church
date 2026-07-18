from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "grace_church_secure_token_2026"

@app.route('/')
def home():
    # Force the engine to load the exact, error-free index.html layout file
   return render_template('church.html')
@app.route('/submit-prayer', methods=['POST'])
def submit_prayer():
    name = request.form.get('name')
    phone = request.form.get('phone')
    request_text = request.form.get('prayer_request')
    
    # This prints your members' prayer requests directly into your black CMD terminal!
    print(f"🙏 New Prayer Request from {name} ({phone}): {request_text}")
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, port=5003)
