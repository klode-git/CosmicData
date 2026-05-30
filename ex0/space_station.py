from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    # --- station_id ---
    # Type: str (text)
    # Rule: must be between 3 and 10 characters long
    # Field(...) means this field is REQUIRED (no default value)
    # min_length / max_length are the constrains
    station_id: str = Field(..., min_length=3, max_length=10)

    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    """Demonstrate SpaceStation validation with valid and invalid data."""

    print("Space Station Data Validation")
    print("=" * 40)

    valid_station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance="2024-01-15T10:30:00",
        is_operational=True,
        notes="Currently docked with supply shuttle"
    )

    print("Valid station created:")
    print(f"    ID:     {valid_station.station_id}")
    print(f"    Name:   {valid_station.name}")
    print(f"    Crew:   {valid_station.crew_size} people")
    print(f"    Power:  {valid_station.power_level}%")
    print(f"    Oxygen: {valid_station.oxygen_level}%")
    print(f"    Status: {'Operational' if valid_station.is_operational else 'Offline'}")
    print(f"    Notes:  {valid_station.notes}")
    print(f"    Maintenance:  {valid_station.last_maintenance}")

    print()
    print("=" * 40)

    print("Expected validation error:")

    try:
        # This will fail because crew_size=25 > 20
        invalid_station = SpaceStation(
            station_id="BAD01",
            name="Broken Station",
            crew_size=25,
            power_level=50.0,
            oxygen_level=89.0,
            last_maintenance="2024-01-15T10:30:00",
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"    Field '{error['loc'][0]}': {error['msg']}")


if __name__ == "__main__":
    main()