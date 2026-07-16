import logging

logging.basicConfig(
    filename="load_balancer.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def log_request(server, status_code, response_time):
    logging.info(
        f"Forwarded to: {server} | Status: {status_code} | Response Time: {response_time:.2f} ms"
    )

def log_error(server, error):
    logging.error(
        f"Server: {server} | Error: {error}"
    )