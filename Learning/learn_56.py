# WRITE YOUR FUNCTIONS HERE
def total_attendance(attendance):
    """
    Returns a dict mapping each student to the number of days
    they were present (value 1) across all weekdays.
    """
    # ── YOUR CODE ──
    dic = {}
    for day in attendance:
        for student, present in attendance[day].items():
            if student not in dic:
                dic[student] = present
            else:
                dic[student] += present
    return dic


def most_present(attendance):
    """
    Returns (student_name, total_days_present) for the student
    with the highest attendance. Tie‑breaker: alphabetically first name.
    If attendance is empty, return (None, 0).
    """
    # ── YOUR CODE ──

    data = total_attendance(attendance)
    if not data:
        return (None, 0)
    
    sort = max(data, key=lambda s: (data[s], -ord(s[0])))
    return (sort, data[sort])


# FREEZE CODE BEGIN
def _visible_tests():
    data = {
        "Mon": {"Alice": 1, "Bob": 0, "Cara": 1},
        "Tue": {"Alice": 1, "Bob": 1},
        "Wed": {"Bob": 1, "Cara": 0},
        "Thu": {"Cara": 1},
        "Fri": {}
    }
    print(total_attendance(data))       # {'Alice': 2, 'Bob': 2, 'Cara': 2}
    print(most_present(data))           # ('Alice', 2)

if __name__ == "__main__":
    _visible_tests()
# FREEZE CODE END
