import time


def retry_operation(func, retries=3):

    for attempt in range(retries):

        try:
            return func()

        except Exception as e:

            print(f"Retry {attempt+1}: {e}")

            time.sleep(2)

    raise Exception("Operation failed")