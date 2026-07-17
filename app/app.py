from flask import Flask, render_template
import socket
import platform
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():

    hostname = socket.gethostname()

    os_name = platform.system()

    python_version = platform.python_version()

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return render_template(
        "index.html",
        hostname=hostname,
        os_name=os_name,
        python_version=python_version,
        current_time=current_time,
        version="1.0.0",
        environment="Development"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)