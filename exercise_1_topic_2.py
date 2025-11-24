import time
from queue import Queue

request_queue = Queue()

request_id = 0

def generate_request():
    global request_id
    request_id += 1
    request = f"Application №{request_id}"
    request_queue.put(request)
    print(f"Formed: {request}")

def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Processing: {request}")
    else:
        print("The queue is empty - there are no applications to process.")

def main():
    try:
        while True:
            generate_request()   # нова заявка
            time.sleep(1)        # затримка
            process_request()    # обробка заявки
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nThe program has been completed by the user.")


if __name__ == "__main__":
    main()