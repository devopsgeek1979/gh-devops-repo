from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "DevOps Demo App Running!"

@app.route('/version')
def version():
    return "Version 1.0 - GitOps Enabled"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
