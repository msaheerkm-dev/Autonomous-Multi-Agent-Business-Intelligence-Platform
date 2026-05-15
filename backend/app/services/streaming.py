from fastapi.responses import StreamingResponse
import time


def stream_text(text):

    def generate():

        for word in text.split():

            yield word + " "

            time.sleep(0.05)

    return StreamingResponse(generate(), media_type="text/plain")