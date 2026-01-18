print("DEBUG: solver module imported")
from typing import Dict, Tuple, List, Optional
from models import InstanceData, Course, TimeSlot
from constraints import check_all_hard_constraints, compute_soft_penalty, Assignment

class TimetableSolver:
    def __init__(self, data: InstanceData):
        self.data = data
        self.variables: List[Tuple[str, int]] = []
        for course in data.courses:
            for i in range(course.hours_per_week):
                self.variables.append((course.id, i))
        self.best_assignment: Optional[Assignment] = None
        self.best_penalty: Optional[int] = None

        self._course_map = {c.id: c for c in self.data.courses}


    def _domain_for_variable(self, var: Tuple[str, int]) -> List[Tuple[str, str, int]]:
        course_id, _idx = var
        course = self._course_map[course_id]
        teacher_id = course.teacher_id
        domain = []
        for room in self.data.rooms:
            for ts_idx, ts in enumerate(self.data.timeslots):
                domain.append((teacher_id, room.id, ts_idx))
        return domain

    def solve(self) -> Optional[Assignment]:
        assignment: Assignment = {}
        if self._backtrack(assignment, 0):
            return self.best_assignment
        return None


    def _backtrack(self, assignment: Assignment, var_index: int) -> bool:
        if var_index == len(self.variables):
            penalty = compute_soft_penalty(self.data, assignment, self.data.timeslots)
            if self.best_penalty is None or penalty < self.best_penalty:
                self.best_penalty = penalty
                self.best_assignment = assignment.copy()
            return True

        var = self.variables[var_index]
        domain = self._domain_for_variable(var)
        domain.sort(key=lambda choice: choice[2])

        solution_found = False
        for value in domain:
            if check_all_hard_constraints(self.data, assignment, var, value):
                assignment[var] = value
                found = self._backtrack(assignment, var_index + 1)
                solution_found = solution_found or found
                del assignment[var]

        return solution_found
