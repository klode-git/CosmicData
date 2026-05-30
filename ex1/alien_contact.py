from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from typing import Optional
from enum import Enum


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(..., min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(..., ge=0.0, le=10.0)
    duration_minutes: int = Field(..., ge=1, le=1440)
    witness_count: int = Field(..., ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def validate_contact_rules(self) -> 'AlienContact':
        """Apply business rules that span multiple fields."""

        # --- RULE 1: Contact ID must start with "AC" ---
        # .startswith() is a Python string method that checks
        # the beginning of a string.
        if not self.contact_id.startswith("AC"):
            raise ValueError(
                f"Contact ID must start with 'AC', got: '{self.contact_id}'"
            )
        
        # --- RULE 2: Physical contact must be verified ---
        # We check TWO fields together: contact_type AND is_verified.
        # This kind of cross-field rule is impossible with Field() alone.
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError(
                "Physical contact reports must be verified (is_verified=True)"
            )
        
        # --- RULE 3: Telepathic contact needs 3+ witnesses ---
        # Again, two fields checked together.
        if (self.contact_type == ContactType.telepathic
            and self.witness_count < 3):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        
        # --- RULE 4: Strong signals (> 7.0) should have a message ---
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError(
                "Strong signals (> 7.0) should include a received message"
            )
        
        return self
    

def main() -> None:
    """Show valid and invalid alien contact reports."""

    print("Alien Contact Log Validation")
    print("=" * 40)

    valid_contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp="2024-06-15T03:22:00",
        location="Area 51, Nevada",
        contact_type=ContactType.radio,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
        is_verified=False
    )

    print("Valid contact report:")
    print(f"    ID:         {valid_contact.contact_id}")
    print(f"    Type:       {valid_contact.contact_type.value}")
    print(f"    Location:   {valid_contact.location}")
    print(f"    Signal:     {valid_contact.signal_strength}/10")
    print(f"    Duration:   {valid_contact.duration_minutes} minutes")
    print(f"    Witnesses:  {valid_contact.witness_count}")
    print(f"    Message:    '{valid_contact.message_received}'")

    print()
    print("=" * 40)

    print("Expected validation error:")
    
    try:
        invalid_contact = AlienContact(
            contact_id="AC_2024_002",
            timestamp="2024-06-15T04:00:00",
            location="Roswell, New Mexico",
            contact_type=ContactType.telepathic,  # needs 3+ witnesses
            signal_strength=5.0,
            duration_minutes=10,
            witness_count=1,                      # ← INVALID: only 1 witness
            is_verified=False
        )
    except ValueError as e:
        for error in e.errors():
            print(f"  {error['msg']}")


if __name__ == "__main__":
    main()
