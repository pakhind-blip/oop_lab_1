import csv
import os
from typing import List, Callable, Any

__location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__))
)

class City:
    def __init__(self, city: str, country: str, temperature: float):
        self.city = city
        self.country = country
        self.temperature = temperature

    def __repr__(self):
        return f"City(city={self.city!r}, country={self.country!r}, temperature={self.temperature!r})"

class DataLoader:
    def __init__(self, filepath: str):
        self.filepath = filepath

    def load_cities(self) -> List[City]:
        cities: List[City] = []
        with open(self.filepath, newline='', encoding='utf-8') as f:
            rows = csv.DictReader(f)
            for r in rows:
                # parse temperature
                try:
                    temp = float(r['temperature'])
                except (ValueError, KeyError):
                    temp = None
                city_obj = City(r.get('city', ''), r.get('country', ''), temp)
                cities.append(city_obj)
        return cities

class CityTable:
    def __init__(self, cities: List[City]):
        self.cities = cities

    def first_n(self, n: int) -> List[City]:
        return self.cities[:n]

    def filter(self, condition: Callable[[City], bool]) -> 'CityTable':
        filtered = [c for c in self.cities if condition(c)]
        return CityTable(filtered)

    def aggregate(self, key: str, func: Callable[[List[Any]], Any]) -> Any:
        values: List[Any] = []
        for c in self.cities:
            val = getattr(c, key, None)
            if isinstance(val, (int, float)) and val is not None:
                values.append(val)
        if not values:
            return None
        return func(values)

def main():
    loader = DataLoader(os.path.join(__location__, 'Cities.csv'))
    cities_list = loader.load_cities()

    table = CityTable(cities_list)

    # Print first 5 cities
    for city in table.first_n(5):
        print(city)
        print()

    # Print average temperature of all cities
    avg_temp_all = table.aggregate('temperature', lambda vals: sum(vals)/len(vals))
    print("Average temperature of all cities:")
    print(avg_temp_all)
    print()

    # Print cities in Germany
    germany_table = table.filter(lambda c: c.country == 'Germany')
    print("All the cities in Germany:")
    for c in germany_table.cities:
        print([c.city, c.country])
    print()

    # Print cities in Spain with temperature > 12°C
    spain_table = table.filter(lambda c: c.country == 'Spain' and c.temperature is not None and c.temperature > 12.0)
    print("All the cities in Spain with temperature above 12°C:")
    for c in spain_table.cities:
        print([c.city, c.country, c.temperature])
    print()

    # Count number of unique countries
    # We use aggregate on a key but we need a special function
    unique_countries = len(set(c.country for c in table.cities))
    print("The number of unique countries is:")
    print(unique_countries)
    print()

    # Average temperature for cities in Germany
    avg_temp_germany = germany_table.aggregate('temperature', lambda vals: sum(vals)/len(vals))
    print("The average temperature of all the cities in Germany:")
    print(avg_temp_germany)
    print()

    # Max temperature for cities in Italy
    italy_table = table.filter(lambda c: c.country == 'Italy' and c.temperature is not None)
    max_temp_italy = italy_table.aggregate('temperature', max)
    print("The max temperature of all the cities in Italy:")
    print(max_temp_italy)
    print()

if __name__ == '__main__':
    main()

