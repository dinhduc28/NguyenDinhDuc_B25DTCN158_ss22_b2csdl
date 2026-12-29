
import re


def make_visits():
    # Tạo lịch khám mẫu đã được sắp xếp.
    return [
        ("BS101", "08:00", "BN2001"),
        ("BS101", "09:30", "BN2005"),
        ("BS104", "08:30", "BN2002"),
        ("BS104", "10:00", "BN2006"),
        ("BS104", "14:00", "BN2009"),
        ("BS108", "07:30", "BN2003"),
        ("BS112", "08:00", "BN2004"),
        ("BS112", "13:30", "BN2008")
    ]


def check_time(time):
    # Kiểm tra giờ theo định dạng HH:MM từ 07:00 đến 17:00.
    if not isinstance(time, str):
        return False

    if not re.fullmatch(r"\d{2}:\d{2}", time):
        return False

    hour, minute = map(int, time.split(":"))

    if minute > 59:
        return False

    total_minutes = hour * 60 + minute

    return 7 * 60 <= total_minutes <= 17 * 60


def check_doctor_code(doctor_code):
    # Kiểm tra mã bác sĩ.
    return (
        isinstance(doctor_code, str)
        and re.fullmatch(r"BS\d{3}", doctor_code.upper()) is not None
    )


def check_patient_code(patient_code):
    # Kiểm tra mã bệnh nhân.
    return (
        isinstance(patient_code, str)
        and re.fullmatch(r"BN\d{4}", patient_code.upper()) is not None
    )


def first_position(visits, doctor_code):
    # Tìm vị trí đầu tiên có mã bác sĩ >= mã cần tìm.
    left = 0
    right = len(visits)

    doctor_code = doctor_code.upper()

    while left < right:
        mid = (left + right) // 2

        if visits[mid][0] >= doctor_code:
            right = mid
        else:
            left = mid + 1

    return left


def after_last(visits, doctor_code):
    # Tìm vị trí đầu tiên có mã bác sĩ > mã cần tìm.
    left = 0
    right = len(visits)

    doctor_code = doctor_code.upper()

    while left < right:
        mid = (left + right) // 2

        if visits[mid][0] > doctor_code:
            right = mid
        else:
            left = mid + 1

    return left


def find_doctor_visits(visits, doctor_code):
    # Trả về vị trí đầu và vị trí ngay sau lượt cuối.
    start = first_position(visits, doctor_code)
    end = after_last(visits, doctor_code)

    return start, end


def add_visit(visits, doctor_code, time, patient_code):
    # Chuẩn hóa mã về chữ in hoa.
    doctor_code = doctor_code.upper()
    patient_code = patient_code.upper()

    # Kiểm tra dữ liệu đầu vào.
    if not check_doctor_code(doctor_code):
        return False, None, "Mã bác sĩ phải có dạng BS và 3 chữ số"

    if not check_time(time):
        return False, None, "Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00"

    if not check_patient_code(patient_code):
        return False, None, "Mã bệnh nhân phải có dạng BN và 4 chữ số"

    # Tìm đoạn lịch của bác sĩ.
    start = first_position(visits, doctor_code)
    end = after_last(visits, doctor_code)

    # Tìm vị trí chèn theo giờ bằng tìm kiếm nhị phân.
    left = start
    right = end

    while left < right:
        mid = (left + right) // 2

        if visits[mid][1] < time:
            left = mid + 1
        else:
            right = mid

    insert_position = left

    # Không cho phép trùng giờ của cùng bác sĩ.
    if (
        insert_position < end
        and visits[insert_position][0] == doctor_code
        and visits[insert_position][1] == time
    ):
        return (
            False,
            None,
            f"Bác sĩ {doctor_code} đã có lịch lúc {time}"
        )

    # Chèn lượt khám vào đúng vị trí.
    visits.insert(
        insert_position,
        (doctor_code, time, patient_code)
    )

    return True, insert_position, None
