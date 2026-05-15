import time


def track_latency(func):

    start = time.time()

    result = func()

    end = time.time()

    print(f"Latency: {end-start}")

    return result