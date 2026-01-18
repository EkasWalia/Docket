print("Starting timetable solver...")
from models import Course, Teacher, Room, TimeSlot, InstanceData
from solver import TimetableSolver


def main():
    print("DEBUG: main() started")

    # Minimal in-code instance (ignore JSON for now)
    courses = [
        Course(id="C1", name="Math Analysis", teacher_id="T1", group_id="G1", hours_per_week=2),
        Course(id="C2", name="Physics",       teacher_id="T2", group_id="G1", hours_per_week=2),
    ]

    teachers = [
        Teacher(id="T1", name="Dr. Math"),
        Teacher(id="T2", name="Dr. Phys"),
    ]

    rooms = [
        Room(id="R1", name="Room-101", capacity=40, is_lab=False),
    ]

    timeslots = [
        TimeSlot(day=0, slot=0),
        TimeSlot(day=0, slot=1),
        TimeSlot(day=1, slot=0),
        TimeSlot(day=1, slot=1),
    ]

    instance = InstanceData(
        courses=courses,
        teachers=teachers,
        rooms=rooms,
        timeslots=timeslots,
    )

    print("DEBUG: instance built, courses:", [c.id for c in instance.courses])

    solver = TimetableSolver(instance)
    print("DEBUG: solver created, starting solve()")

    solution = solver.solve()
    print("DEBUG: solve() returned")

    if solution is None:
        print("No feasible timetable found.")
    else:
        print("Solution size:", len(solution))
        for (cid, idx), (tid, rid, ts_idx) in solution.items():
            print("  var", (cid, idx), "->", (tid, rid, ts_idx))


if __name__ == "__main__":
    print("DEBUG: __name__ == '__main__' block running")
    main()
