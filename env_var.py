import os

value = os.environ.get("MY_SURNAME")
if value:
    print(f"MY_SURNAME = {value}")
else:
    print("Змінна MY_SURNAME не знайдена")
