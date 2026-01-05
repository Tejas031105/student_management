from dataclasses import dataclass
from typing import Optional

from dataclasses_json import dataclass_json


@dataclass_json
@dataclass
class StudentDTO:
    """Lightweight data transfer object returned by the API.
    We keep API responses decoupled from Django models by using a dataclass.
    """

    id: Optional[int]
    name: str
    email: str
    age: int
    course_name: str
    created_at: str

    @staticmethod
    def from_model(student) -> "StudentDTO":
        """Create a DTO from a Student model instance."""
        return StudentDTO(
            id=student.id,
            name=student.name,
            email=student.email,
            age=student.age,
            course_name=student.course.course_name,
            created_at=student.created_at.isoformat(),
        )
