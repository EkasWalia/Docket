```markdown
# Docket – Constraint‑Based Timetable Engine 🧠📅

Docket is a **mini AI timetable brain** that auto‑generates conflict‑free schedules for classes using **backtracking and constraints**, instead of Excel hacks and manual trial‑and‑error.[web:71][web:74]  
Give it courses, teachers, rooms, and time slots – it searches the space of all possibilities and builds a timetable where **no teacher, room, or class group collides.**

---

## Why this is crazy useful

- **Kills timetable chaos**  
  No more “Sir is in two rooms at 9 AM” or “same section has 3 classes at once”. The engine encodes these as hard constraints and simply never produces an invalid schedule.[web:71][web:74]

- **Looks like serious algorithmic stuff**  
  Under the hood it uses **backtracking over a constraint satisfaction problem (CSP)** – the same style used in Sudoku solvers, N‑Queens, and research timetabling papers, but packaged in clean Python code.[web:27][web:74]

- **Extremely explainable**  
  Everything is in a few files:  
  - `models.py` → Courses/Teachers/Rooms/TimeSlots  
  - `constraints.py` → Logic: who can be where, when  
  - `solver.py` → Search algorithm (backtracking)  
  - `main.py` → Build instance + print timetable  

Perfect for showing off reasoning + clean architecture in a GitHub / LinkedIn post.

---

## How it works (high‑level logic)

At a high level, Docket does this:

1. Breaks each course into **variables**:  
   - Example: `C1` (Math) with 3 hours/week → `('C1', 0)`, `('C1', 1)`, `('C1', 2)`  

2. For each variable, it tries **all possible combinations** of:  
   - teacher, room, time slot → `(teacher_id, room_id, timeslot_index)`  

3. For every tentative choice, it checks **hard constraints**:  
   - A teacher cannot teach two classes at the same time.  
   - A class group cannot be in two rooms at the same time.  
   - A room cannot host two classes at the same time.[web:71][web:74]

4. If a choice breaks a rule, it **backtracks** and tries another option, exploring the search tree smartly instead of brute force.[web:27]

5. Once all variables are assigned, it optionally computes a **soft penalty** (e.g. “Math at 8 AM is bad”) and keeps the best timetable found.

---

## Getting started

### Prerequisites

- Python 3.8+ (works great with 3.10+, but type hints are written to be backward‑compatible).  
- A terminal (macOS, Linux, or Windows).

### Run locally

```bash
# 1. Go to the project folder
cd ~/Desktop/Docket   # or your path

# 2. Run the solver
python3 main.py       # or `python main.py` / `py main.py` on Windows
```

Out of the box, `main.py` builds a small sample instance in code (or from `data_example.json`, if configured) and prints a schedule like:

```text
Solution size: 4
var ('C1', 0) -> ('T1', 'R1', 1)
var ('C1', 1) -> ('T1', 'R1', 3)
var ('C2', 0) -> ('T2', 'R1', 0)
var ('C2', 1) -> ('T2', 'R1', 2)
```

You can plug in your own data by editing the JSON / instance builder.

---

## Project structure

```text
Docket/
├── models.py        # Core data models (Course, Teacher, Room, TimeSlot, InstanceData)
├── constraints.py   # All timetable rules (teacher/group/room conflicts, soft penalties)
├── solver.py        # Backtracking-based CSP solver
├── main.py          # Entry point: builds instance, runs solver, prints solution
└── data_example.json  # Example dataset (courses, teachers, rooms, timeslots)
```

Each file is small and focused so you can walk through the entire logic in a viva, blog, or LinkedIn post without hand‑waving.

---

## Customizing for your college / use case

You can easily adapt Docket to real data:

- Add more **courses** and **hours_per_week**.  
- Add more **rooms** (labs, lecture halls) with capacities.  
- Extend `constraints.py` with extra rules, for example:  
  - Maximum 3 classes per day per group.  
  - No labs on Friday afternoon.  
  - “Gap minimization” for students or teachers using soft penalties.[web:74]

Because everything is encoded as Python functions, you can keep stacking constraints until the timetable starts to feel like a real‑world university scheduler.

---

## Why Docket stands out on a portfolio

- Not just another CRUD app; it’s a **search + optimization engine**.  
- Uses **CSP + backtracking**, which is academically respectable and directly connects to AI/algorithms courses.[web:74]  
- Cleanly structured, well‑typed Python – easy to extend into:  
  - A FastAPI / Flask API.  
  - A pretty frontend (React, Next.js, etc.).  
  - A “what‑if” tool: change a rule, rerun, see a new timetable.

> “Docket turns timetable headaches into a constraint satisfaction problem and then crushes it with pure logic.”
