from config import ACTIVE_SERVERS

current_server = 0


def get_next_server():

    global current_server

    if len(ACTIVE_SERVERS) == 0:
        return None

    server = ACTIVE_SERVERS[current_server]

    current_server = (current_server + 1) % len(ACTIVE_SERVERS)

    return server