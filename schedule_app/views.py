from django.shortcuts import render

def schedule(request):
    # Schedule data: rows are time slots, columns are days
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    schedule_rows = [
        {
            "time": "08:30 - 09:20",
            "slots": [
                {"subject": "Mathematics", "code": "MAT101", "room": "A-201", "type": "theory"},
                {"subject": "Physics", "code": "PHY102", "room": "B-105", "type": "theory"},
                {"subject": "Mathematics", "code": "MAT101", "room": "A-201", "type": "theory"},
                {"subject": "English", "code": "ENG110", "room": "C-301", "type": "theory"},
                {"subject": "Physics Lab", "code": "PHY102L", "room": "Lab-2", "type": "lab"},
                {"subject": "Library / Self Study", "code": "", "room": "Library", "type": "free"},
            ],
        },
        {
            "time": "09:20 - 10:10",
            "slots": [
                {"subject": "Python Programming", "code": "CSE201", "room": "Lab-1", "type": "lab"},
                {"subject": "Mathematics", "code": "MAT101", "room": "A-201", "type": "theory"},
                {"subject": "English", "code": "ENG110", "room": "C-301", "type": "theory"},
                {"subject": "Physics", "code": "PHY102", "room": "B-105", "type": "theory"},
                {"subject": "Physics Lab", "code": "PHY102L", "room": "Lab-2", "type": "lab"},
                {"subject": "Sports / Activities", "code": "", "room": "Ground", "type": "activity"},
            ],
        },
        {
            "time": "10:10 - 10:25",
            "is_break": True,
            "label": "Short Break",
        },
        {
            "time": "10:25 - 11:15",
            "slots": [
                {"subject": "Python Programming", "code": "CSE201", "room": "Lab-1", "type": "lab"},
                {"subject": "Data Structures", "code": "CSE202", "room": "A-305", "type": "theory"},
                {"subject": "Physics", "code": "PHY102", "room": "B-105", "type": "theory"},
                {"subject": "Mathematics", "code": "MAT101", "room": "A-201", "type": "theory"},
                {"subject": "Data Structures", "code": "CSE202", "room": "A-305", "type": "theory"},
                {"subject": "Mentoring", "code": "", "room": "Staff Room", "type": "mentor"},
            ],
        },
        {
            "time": "11:15 - 12:05",
            "slots": [
                {"subject": "English", "code": "ENG110", "room": "C-301", "type": "theory"},
                {"subject": "Data Structures", "code": "CSE202", "room": "A-305", "type": "theory"},
                {"subject": "Web Development", "code": "CSE210", "room": "Lab-3", "type": "lab"},
                {"subject": "Python Programming", "code": "CSE201", "room": "A-202", "type": "theory"},
                {"subject": "English", "code": "ENG110", "room": "C-301", "type": "theory"},
                {"subject": "Club Activities", "code": "", "room": "Seminar Hall", "type": "activity"},
            ],
        },
        {
            "time": "12:05 - 01:00",
            "is_break": True,
            "label": "Lunch Break",
        },
        {
            "time": "01:00 - 01:50",
            "slots": [
                {"subject": "Data Structures Lab", "code": "CSE202L", "room": "Lab-1", "type": "lab"},
                {"subject": "Web Development", "code": "CSE210", "room": "Lab-3", "type": "lab"},
                {"subject": "Web Development", "code": "CSE210", "room": "Lab-3", "type": "lab"},
                {"subject": "Data Structures", "code": "CSE202", "room": "A-305", "type": "theory"},
                {"subject": "Python Programming", "code": "CSE201", "room": "A-202", "type": "theory"},
                {"subject": "-", "code": "", "room": "", "type": "free"},
            ],
        },
        {
            "time": "01:50 - 02:40",
            "slots": [
                {"subject": "Data Structures Lab", "code": "CSE202L", "room": "Lab-1", "type": "lab"},
                {"subject": "Web Development", "code": "CSE210", "room": "Lab-3", "type": "lab"},
                {"subject": "Seminar / Workshop", "code": "", "room": "Seminar Hall", "type": "activity"},
                {"subject": "Value Education", "code": "VED101", "room": "C-201", "type": "theory"},
                {"subject": "Project Work", "code": "CSE299", "room": "Lab-1", "type": "lab"},
                {"subject": "-", "code": "", "room": "", "type": "free"},
            ],
        },
    ]

    context = {
        "days": days,
        "schedule_rows": schedule_rows,
        "student_name": "Student Name",
        "reg_no": "REG2026001",
        "department": "Computer Science and Engineering",
        "semester": "Semester III",
        "academic_year": "2026 - 2027",
        "section": "A",
    }
    return render(request, "schedule.html", context)
