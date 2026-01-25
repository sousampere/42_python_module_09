#!/usr/bin/python3


from pydantic import model_validator


try:
    from typing import Optional
    from pydantic import BaseModel, Field
    from datetime import datetime
    from enum import Enum
except Exception as e:
    print(f"Module not found: {e}")
    print("Exiting.")
    exit()


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strenght: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(max_length=500, default=None)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validate(self) -> "AlienContact":
        if not self.contact_id.startswith('AC'):
            raise ValueError('Contact ID must start with "AC" (Alien Contact)')
        if self.contact_type == ContactType.PHYSICAL and\
                not self.is_verified:
            raise ValueError('Physical contact reports must be verified')
        if self.contact_type == ContactType.TELEPATHIC and\
                self.witness_count < 3:
            raise ValueError(
                'Telepathic contact requires at least 3 witnesses')
        if self.signal_strenght > 7 and self.message_received is None:
            raise ValueError(
                'Strong signals (> 7.0) should include received messages')
        return self


def main() -> None:
    print('Alien Contact Log Validation')
    print('======================================')
    try:
        contact = AlienContact(
            contact_id='AC_2024_001',
            timestamp="2024-05-20T15:30:00",
            contact_type='radio',
            location='Area 51, Nevada',
            signal_strenght=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received='Greetings from Zeta Reticuli'
        )
    except Exception as e:
        print(f'error when creating alien contact: {e.errors()[0]['msg']}')
        exit(1)
    print('Valid contact report:')
    print(f'ID: {contact.contact_id}')
    print(f'Type: {contact.contact_type}')
    print(f'Location: {contact.location}')
    print(f'Signal: {contact.signal_strenght}/10')
    print(f'Duration: {contact.duration_minutes} minutes')
    print(f'Witness: {contact.witness_count}')
    print(f'Message: \'{contact.message_received}\'')
    print('')
    print('======================================')
    print('Expected validation error:')
    try:
        contact = AlienContact(
            contact_id='AC_2024_001',
            timestamp="2024-05-20T15:30:00",
            contact_type='telepathic',
            location='Area 51, Nevada',
            signal_strenght=8.5,
            duration_minutes=45,
            witness_count=1,
            message_received='Greetings from Zeta Reticuli'
        )
    except Exception as e:
        print(f'{e.errors()[0]['msg']}')
    return None


if __name__ == '__main__':
    main()
