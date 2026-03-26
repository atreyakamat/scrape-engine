from dataclasses import dataclass
from typing import List

@dataclass
class Challenge:
    name: str
    difficulty: str
    success_rate: str
    link: str

@dataclass
class Role:
    name: str
    category: str
    description: str
    skills: List[str]
    link: str
