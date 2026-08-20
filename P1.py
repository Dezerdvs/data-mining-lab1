import time
import json
import random
from datetime import datetime


class VehicleIoTDevice:
    def __init__(self, vehicle_id):
        self.vehicle_id = vehicle_id
        self.fuel_level = 300.0  # Літрів у баку

    def generate_telemetry(self):
        # Емулюємо звичайну витрату палива або різкий злив
        drop = random.choices([0.2, 15.0], weights=[0.95, 0.05])[0]
        self.fuel_level = max(0, self.fuel_level - drop)

        data = {
            "vehicle_id": self.vehicle_id,
            "timestamp": datetime.now().isoformat(),
            "speed": random.randint(60, 90),
            "fuel_level": round(self.fuel_level, 2)
        }
        return json.dumps(data)  # Ввід даних


def server_process_data(json_payload, previous_fuel_state):
    """Емуляція обробки даних на сервері"""
    data = json.loads(json_payload)
    print(
        f"[{data['timestamp']}] Дані авто {data['vehicle_id']}: Швидкість {data['speed']} км/год, Паливо: {data['fuel_level']} л.")

    # Обробка даних: примітивна бізнес-логіка
    if previous_fuel_state - data['fuel_level'] > 5:
        print(f"!!! АЛЕРТ: Можливий злив палива на авто {data['vehicle_id']} !!!")

    return data['fuel_level']


# Запуск системи (Отримання результату)
if __name__ == "__main__":
    truck_sensor = VehicleIoTDevice("TRUCK-AA1234")
    last_fuel = 300.0

    print("--- Запуск моніторингу FleetTrack Pro ---")
    for _ in range(5):
        payload = truck_sensor.generate_telemetry()
        last_fuel = server_process_data(payload, last_fuel)
        time.sleep(1)