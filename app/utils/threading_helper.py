import threading


def run_in_background(task):

    thread = threading.Thread(
        target=task,
        daemon=True
    )

    thread.start()