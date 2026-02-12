timetable = {
    "itp-12": {
        "monday": [
            {"time": "08:00-09:30", "subject": "Math", "teacher": "Dr. Smith", "room": "101"},
            {"time": "10:00-11:30", "subject": "Python", "teacher": "Prof. Lee", "room": "205"}
        ],
        # Add tue, wed, etc.
    },
    # Add itp-22, itp-32, itp-42
}

# Teacher index for reverse lookup
teachers_schedule = {
    "Dr. Smith": {
        "monday": [{"group": "itp-12", "time": "08:00-09:30", "subject": "Math"}]
        # Build this dynamically or manually
    }
    # Add other teachers
}
