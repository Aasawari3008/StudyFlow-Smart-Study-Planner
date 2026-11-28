def strong_subject_ids(student_profiles, threshold=4):
    result = {}
    for profile in student_profiles:
        level = int(profile.get("strength", "1"))
        if level >= threshold:
            result.setdefault(profile["student_id"], set()).add(profile["subject_id"])
    return result


def create_peer_groups(students, profiles, group_size):
    if not students:
        return []

    if group_size < 2:
        raise ValueError("Group size must be at least 2.")

    strong_subjects = strong_subject_ids(profiles)
    group_count = (len(students) + group_size - 1) // group_size
    groups = [[] for _ in range(group_count)]
    group_strength = [set() for _ in range(group_count)]

    ordered_students = sorted(
        students,
        key=lambda student: (
            -len(strong_subjects.get(student["student_id"], set())),
            -sum(
                int(profile["strength"])
                for profile in profiles
                if profile["student_id"] == student["student_id"]
            ),
            student["name"].lower()
        )
    )

    for student in ordered_students:
        student_subjects = strong_subjects.get(student["student_id"], set())
        candidates = [
            index for index, group in enumerate(groups)
            if len(group) < group_size
        ]

        def placement_score(index):
            collisions = len(student_subjects & group_strength[index])
            new_subjects = len(student_subjects - group_strength[index])
            return (collisions == 0, new_subjects, -len(groups[index]))

        candidate = max(candidates, key=placement_score)
        groups[candidate].append(student)
        group_strength[candidate].update(student_subjects)

    return [
        {
            "group_number": index + 1,
            "students": group,
            "strong_subjects": sorted(group_strength[index])
        }
        for index, group in enumerate(groups)
        if group
    ]
