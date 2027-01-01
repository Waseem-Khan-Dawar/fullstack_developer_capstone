import json
from pathlib import Path
from .models import CarMake, CarModel


def initiate():
    file_path = (
        Path(__file__).resolve().parents[1]
        / "database"
        / "data"
        / "car_records.json"
    )

    with open(file_path, "r") as file:
        data = json.load(file)

    for car in data["cars"]:
        make, created = CarMake.objects.get_or_create(
            name=car["make"]
        )

        CarModel.objects.get_or_create(
            car_make=make,
            name=car["model"],
            type=car["bodyType"],
            year=car["year"]
        )

    print("Car data populated successfully!")
