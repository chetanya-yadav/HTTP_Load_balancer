import threading
import time
import requests

from config import SERVERS, ACTIVE_SERVERS


def check_servers():
    while True:

        ACTIVE_SERVERS.clear()

        for server in SERVERS:

            try:
                response = requests.get(server, timeout=1)

                if response.status_code == 200:
                    ACTIVE_SERVERS.append(server)
                    print(f"{server} is UP")

            except:
                print(f"{server} is DOWN")

        time.sleep(5)


def start_health_check():
    thread = threading.Thread(target=check_servers)
    thread.daemon = True
    thread.start()