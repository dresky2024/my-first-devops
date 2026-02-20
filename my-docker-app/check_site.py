import requests
import time

URL = "http://localhost:8080"

def check_status():
    try:
        response = requests.get(URL)
        if response.status_code == 200:
            print(f"[{time.strftime('%H:%M:%S')}] ✅ Сайт работает! Статус: 200")
        else:
            print(f"[{time.strftime('%H:%M:%S')}] ⚠️ Что-то не так. Статус: {response.status_code}")
    except Exception as e:
        print(f"[{time.strftime('%H:%M:%S')}] ❌ САЙТ УПАЛ! Ошибка: {e}")

if __name__ == "__main__":
    print("Начинаю мониторинг...")
    for _ in range(5):  # Проверим 5 раз с интервалом
        check_status()
        time.sleep(5)
