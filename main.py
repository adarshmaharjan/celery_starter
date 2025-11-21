from proj.tasks import add
import time


def main():
    print("Hello from celery-starter!")
    signature_add = add.signature((2, 2), countdown=10)
    result = signature_add.delay()

    while True:
        if result.ready():
            if result.failed():
                print(f"Task failed with exception: {result.state}")
            else:
                response = result.get(timeout=1)
                print(f"Task result: {response}")
            break
        else:
            print("Task is still processing...")
        time.sleep(1)


if __name__ == "__main__":
    main()
