import os  # Read configuration values from environment variables.
import socket  # Find the hostname of the machine running this app.

from flask import Flask, render_template  # Create the web app and render HTML templates.


# Create the Flask application object.
app = Flask(__name__)


# Register this function as the handler for HTTP GET requests to "/".
@app.route("/")
def home():
    # Use MESSAGE when it is configured; otherwise show a default message.
    message = os.environ.get("MESSAGE", "Python makes containers easier to understand!")

    # Render templates/home.html and pass values that the template can display.
    return render_template("home.html", message=message, host_name=socket.gethostname())


# Liveness endpoint used by the Docker HEALTHCHECK.
@app.route("/healthz")
def healthz():
    return "ok"


# Run the development server only when this file is executed directly.
if __name__ == "__main__":
    # Convert the PORT environment variable from text into an integer.
    port = int(os.environ.get("PORT", "8080"))

    # Listen on every network interface so Docker can expose the application.
    app.run(host="0.0.0.0", port=port)