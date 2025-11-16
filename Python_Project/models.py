from dataclasses import dataclass, asdict
from typing import List

@dataclass
class Applicant:
    name: str
    email: str
    phone: str
    dob: str
    gender: str
    qualification: str
    cgpa: float
    skills: List[str]
    preferred_location: str

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Applicant":
        return Applicant(
            name=data.get("name", ""),
            email=data.get("email", ""),
            phone=data.get("phone", ""),
            dob=data.get("dob", ""),
            gender=data.get("gender", ""),
            qualification=data.get("qualification", ""),
            cgpa=float(data.get("cgpa", 0.0)),
            skills=data.get("skills", []),
            preferred_location=data.get("preferred_location", "")
        )

    def pretty_print(self) -> str:
        skills_str = ", ".join(self.skills) if self.skills else "N/A"
        return (
            f"Name               : {self.name}\n"
            f"Email              : {self.email}\n"
            f"Phone              : {self.phone}\n"
            f"DOB                : {self.dob}\n"
            f"Gender             : {self.gender}\n"
            f"Qualification      : {self.qualification}\n"
            f"CGPA               : {self.cgpa}\n"
            f"Skills             : {skills_str}\n"
            f"Preferred Location : {self.preferred_location}"
        )
