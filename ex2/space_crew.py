#!/usr/bin/python3


try:
    from pydantic import BaseModel, Field, model_validator
    from enum import Enum
    from datetime import datetime
    from typing import List
except Exception as e:
    print(e)


class Rank(Enum):
    CADET = 'cadet'
    OFFICER = 'officer'
    LIEUTENANT = 'lieutenant'
    CAPTAIN = 'captain'
    COMMANDER = 'commander'


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default='planned')
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validate(self) -> "SpaceMission":
        # Mission ID must start with "M"
        if not self.mission_id.startswith('M'):
            raise ValueError('Mission ID must start with "M"')

        # Must have at least one Commander or Captain
        member_needed_present = False
        for member in self.crew:
            if member.rank == Rank.CAPTAIN or member.rank == Rank.COMMANDER:
                member_needed_present = True
        if not member_needed_present:
            raise ValueError('Must have at least one Commander or Captain')

        # Long missions (> 365 days) need 50% experienced crew (5+ years)
        experienced_members = 0
        if self.duration_days > 365:
            for member in self.crew:
                if member.years_experience > 5:
                    experienced_members += 1
            if not experienced_members >= len(self.crew) / 2:
                raise ValueError(
                    'Long missions (> 365 days) '
                    'need 50% experienced crew (5+ years)')

        # All crew members must be active
        for member in self.crew:
            if not member.is_active:
                raise ValueError('All crew members must be active')

        return self


def main() -> None:
    try:
        sarah = CrewMember(
            member_id="001",
            name='Sarah Connor',
            rank='commander',
            age=33,
            specialization='Mission Command',
            years_experience=10,
            is_active=True
        )
        john = CrewMember(
            member_id="002",
            name='John Smith',
            rank='lieutenant',
            age=33,
            specialization='Navigation',
            years_experience=10,
            is_active=True
        )
        alice = CrewMember(
            member_id="003",
            name='Alice Johnson',
            rank='officer',
            age=33,
            specialization='Engeneering',
            years_experience=10,
            is_active=True
        )
    except Exception as e:
        print(e)
        exit(1)
    print('Space Mission Crew Validation')
    print('=========================================')
    try:
        mission = SpaceMission(
            mission_name='Mars Colony Establishment',
            mission_id='M2024_MARS',
            destination='Mars',
            duration_days=900,
            budget_millions=2500.0,
            crew=[sarah, john, alice],
            launch_date='2024-05-20T15:30:00'
        )
        print('Valid mission created:')
        print(f'Mission: {mission.mission_name}')
        print(f'ID: {mission.mission_id}')
        print(f'Destination: {mission.destination}')
        print(f'Duration: {mission.duration_days} days')
        print(f'Budget: ${mission.budget_millions:.1f}M')
        print(f'Crew size: {len(mission.crew)}')
        print('Crew members:')
        for member in mission.crew:
            print(f'- {member.name} ({member.rank._value_}) '
                  f'- {member.specialization}')
    except Exception as e:
        print(e)
        exit()
    print('')
    print('=========================================')

    print('Expected validation error:')
    try:
        mission = SpaceMission(
            mission_name='Mars Colony Establishment',
            mission_id='M2024_MARS',
            destination='Mars',
            duration_days=900,
            budget_millions=2500.0,
            crew=[john],
            launch_date='2024-05-20T15:30:00'
        )
    except Exception as e:
        print(e.errors()[0]['msg'])
        exit(1)
    return None


if __name__ == '__main__':
    main()
