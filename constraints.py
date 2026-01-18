from typing import Dict, Tuple, Optional
from models import Course, Teacher, Room, TimeSlot, InstanceData

Assignment = Dict[Tuple[str, int], Tuple[str, str, int]]
# key: (course_id, lesson_index)
# value: (teacher_id, room_id, timeslot_index)


def no_teacher_conflict(
    data: InstanceData,
    assignment: Assignment,
    new_key: Tuple[str, int],
    new_value: Tuple[str, str, int],
) -> bool:
    new_teacher, _room, new_ts = new_value
    for (cid, li), (tid, _rid, ts) in assignment.items():
        if tid == new_teacher and ts == new_ts:
            return False
    return True


def no_group_conflict(
    data: InstanceData,
    assignment: Assignment,
    new_key: Tuple[str, int],
    new_value: Tuple[str, str, int],
) -> bool:
    new_course_id, _ = new_key
    _new_teacher, _room, new_ts = new_value
    new_course = next(c for c in data.courses if c.id == new_course_id)
    for (cid, li), (tid, _rid, ts) in assignment.items():
        if ts != new_ts:
            continue
        course = next(c for c in data.courses if c.id == cid)
        if course.group_id == new_course.group_id:
            return False
    return True


def no_room_conflict(
    data: InstanceData,
    assignment: Assignment,
    new_key: Tuple[str, int],
    new_value: Tuple[str, str, int],
) -> bool:
    _new_teacher, new_room, new_ts = new_value
    for (cid, li), (tid, rid, ts) in assignment.items():
        if rid == new_room and ts == new_ts:
            return False
    return True


def soft_no_early_morning_for_course(
    data: InstanceData,
    course: Course,
    timeslot_index: int,
    timeslot: TimeSlot,
) -> int:
    if course.name.lower().startswith("math") and timeslot.slot == 0:
        return 5
    return 0


def check_all_hard_constraints(
    data: InstanceData,
    assignment: Assignment,
    new_key: Tuple[str, int],
    new_value: Tuple[str, str, int],
) -> bool:
    return (
        no_teacher_conflict(data, assignment, new_key, new_value)
        and no_group_conflict(data, assignment, new_key, new_value)
        and no_room_conflict(data, assignment, new_key, new_value)
    )


def compute_soft_penalty(
    data: InstanceData,
    full_assignment: Assignment,
    timeslots: list[TimeSlot],
) -> int:
    penalty = 0
    for (cid, li), (tid, rid, ts_idx) in full_assignment.items():
        course = next(c for c in data.courses if c.id == cid)
        ts = timeslots[ts_idx]
        penalty += soft_no_early_morning_for_course(data, course, ts_idx, ts)
    return penalty
