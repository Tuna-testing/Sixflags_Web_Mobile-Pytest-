import requests
from datetime import datetime

class ParkManager:
    PARKS = {
        "1": "Cedar Point",
        "4": "Knott's Berry Farm",
        "6": "Worlds of Fun",
        "8": "Dorney Park",
        "12": "Michigan’s Adventure",
        "14": "Valleyfair",
        "20": "Kings Island",
        "25": "Kings Dominion",
        "26": "New Braunfels",
        "27": "Galveston",
        "30": "Carowinds",
        "35": "Great America",
        "40": "Canada’s Wonderland",
        "202": "Cedar Point Shores",
        "203": "Cedar Point Castaway Bay",
        "901": "Six Flags Over Texas",
        "902": "Six Flags Over Georgia",
        "903": "Six Flags St. Louis",
        "905": "SF Great Adventure",
        "906": "Six Flags Magic Mountain",
        "909": "Six Flags America",
        "910": "Six Flags Great America",
        "911": "Hurricane Harbor Los Angeles",
        "913": "Hurricane Harbor Arlington",
        "914": "Six Flags Fiesta Texas",
        "915": "Wild Safari Adventure",
        "920": "Hurricane Harbor Chicago",
        "922": "Six Flags White Water",
        "923": "Great Escape Lodge",
        "924": "Six Flags Great Escape",
        "925": "Hurricane Harbor New Jersey",
        "935": "Six Flags New England",
        "936": "Six Flags Discovery Kingdom",
        "943": "Six Flags Frontier City",
        "944": "Hurricane Harbor Oklahoma City",
        "945": "Six Flags Darien Lake",
        "946": "Hurricane Harbor Phoenix",
        "947": "Hurricane Harbor Splashtown",
        "948": "Hurricane Harbor Rockford",
        "959": "Hurricane Harbor Oaxtepec",
        "960": "Six Flags Mexico",
        "969": "Six Flags La Ronde",
        "942": "Hurricane Harbor Concord"
    }

    @classmethod
    def get_park_name(cls, park_id: str) -> str:
        return cls.PARKS.get(park_id, "unknown")

    @classmethod
    def get_park_id(cls, park_name: str) -> str | None:
        for pid, pname in cls.PARKS.items():
            if pname.lower() == park_name.lower():
                return pid
        return None

    @staticmethod
    def fetch_json(url: str) -> list:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def get_operating_hours_url() -> str:
        return "https://fims.prod.six-mt.com/operating-hours/all-parks"

    @staticmethod
    def format_time(time24: str) -> str:
        try:
            t = datetime.strptime(time24, "%H:%M")
            return t.strftime("%I:%M %p")
        except Exception:
            return time24

    @classmethod
    def get_all_operating_hours(cls):
        arr = cls.fetch_json(cls.get_operating_hours_url())
        open_parks, closed_parks = [], []

        for park in arr:
            park_id = str(park["parkId"])
            park_name = cls.get_park_name(park_id)
            if park["isParkClosed"]:
                closed_parks.append(f"{park_name} - Park ID {park_id} closed")
            else:
                if park["operatings"]:
                    operating = park["operatings"][0]
                    if operating["items"]:
                        item = operating["items"][0]
                        time_from = cls.format_time(item["timeFrom"])
                        time_to = cls.format_time(item["timeTo"])
                        open_parks.append(f"{park_name} - Park ID {park_id} - {time_from} - {time_to}")

        print("Open Parks:")
        for op in open_parks:
            print(op)

        print("\nClosed Parks:")
        for cp in closed_parks:
            print(cp)

    @classmethod
    def park_status(cls, park_name: str) -> str:
        arr = cls.fetch_json(cls.get_operating_hours_url())
        park_id = cls.get_park_id(park_name)
        if not park_id:
            return "Unknown park"

        for park in arr:
            if str(park["parkId"]) == park_id:
                if park["isParkClosed"]:
                    return "Closed"
                if park["operatings"]:
                    operating = park["operatings"][0]
                    if operating["items"]:
                        item = operating["items"][0]
                        return f"{cls.format_time(item['timeFrom'])} - {cls.format_time(item['timeTo'])}"
        return "Closed"

# -------------------------
# Run directly
# -------------------------
if __name__ == "__main__":
    # Show all parks
    ParkManager.get_all_operating_hours()

    # Show specific park status
    park_name = "Knott's Berry Farm"
    print(f"\npark Status of {park_name} is {ParkManager.park_status(park_name)}")