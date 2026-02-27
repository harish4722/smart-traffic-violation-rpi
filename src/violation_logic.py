def check_violation(frame, detections):
    motorcycle_count = 0
    person_count = 0

    for box in detections:
        cls = int(box.cls)

        if cls == 3:  # motorcycle class id
            motorcycle_count += 1
        if cls == 0:  # person class id
            person_count += 1

    if motorcycle_count > 0 and person_count > 2:
        return "Triple Riding", None

    return None, None