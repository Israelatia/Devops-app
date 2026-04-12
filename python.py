from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "<h1>Hello from Kubernetes!</h1><p>The page is working!</p>"

if __name__ == '__main__':
    # חשוב: מאזין על 0.0.0.0 כדי שיהיה נגיש מחוץ לקונטיינר
    app.run(host='0.0.0.0', port=80)