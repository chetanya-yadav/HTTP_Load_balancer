from flask import Flask
import requests
import time

from scheduler import get_next_server
from logger import log_request, log_error
from health_check import start_health_check

app = Flask(__name__)

@app.route("/")
def balance():

    server = get_next_server()

    if server is None:
        return "No backend servers available", 503

    start = time.time()

    try:
        response = requests.get(server)

        end = time.time()
        response_time = (end - start) * 1000

        log_request(server, response.status_code, response_time)

        return response.text

    except Exception as e:
        log_error(server, str(e))
        return "Backend Server Error", 500


if __name__ == "__main__":
    start_health_check()      # Start health check thread first
    app.run(port=8000)        # Then start Flask server