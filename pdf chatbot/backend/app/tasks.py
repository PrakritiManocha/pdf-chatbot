from queue import Queue
from time import sleep
from .utils import faiss_index

# Simulated streaming task
def query_pdf_stream(query_text, k=3):
    queue = Queue()
    results = faiss_index.query(query_text, k=k)
    
    # Stream each result token by token
    for res in results:
        for token in res.split():
            queue.put(token)
            sleep(0.05)  # simulate token delay
        queue.put("\n")
    
    queue.put(None)  # signal end of stream
    return queue
