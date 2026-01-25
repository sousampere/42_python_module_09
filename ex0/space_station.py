#!/usr/bin/python3

try:
    from pydantic import BaseModel, Field
    from datetime import datetime
    from typing import Optional
except Exception as e:
    print(f"Module not found: {e}")
    print("Exiting.")
    exit()


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    # Space station init
    iss = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance="2024-05-20T15:30:00",
        is_operational=True
    )
    # Displaying info
    print('Space Station Data Validation')
    print('========================================')
    print('Valid station created:')
    print(f'ID: {iss.station_id}')
    print(f'Name: {iss.name}')
    print(f'Crew: {iss.crew_size} people')
    print(f'Power: {iss.power_level}%')
    print(f'Oxygen : {iss.oxygen_level}%')
    print(f'Status: {"Operational" if iss.is_operational else ""
                     "Not operational"}')
    print('')
    print('========================================')
    try:
        iss = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=42,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2024-05-20T15:30:00",
            is_operational=True
        )
        print('Everything alright.')
    except Exception as e:
        print('Expected validation error:')
        print(e.errors()[0]['msg'])

    return None


if __name__ == "__main__":
    main()
