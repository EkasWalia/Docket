from dataclasses import dataclass
from typing import List, Dict, Tuple


@dataclass(frozen=True)
class Course:
    id: str          # "C1"
    name: str        # "Physics"
    teacher_id: str  # "T1"
    group_id: str    # "G1" (section / class)
    hours_per_week: int


@dataclass(frozen=True)
class Teacher:
    id: str
    name: str


@dataclass(frozen=True)
class Room:
    id: str
    name: str
    capacity: int
    is_lab: bool = False


@dataclass(frozen=True)
class TimeSlot:
    day: int     # 0..4
    slot: int    # 0..5


@dataclass
class InstanceData:
    courses: List[Course]
    teachers: List[Teacher]
    rooms: List[Room]
    timeslots: List[TimeSlot]

    def teacher_by_id(self, tid: str) -> Teacher:
        return next(t for t in self.teachers if t.id == tid)

    def room_by_id(self, rid: str) -> Room:
        return next(r for r in self.rooms if r.id == rid)
