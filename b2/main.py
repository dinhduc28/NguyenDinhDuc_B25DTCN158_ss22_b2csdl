
from lich_kham import (
    make_visits,
    check_doctor_code,
    check_patient_code,
    check_time,
    first_position,
    after_last,
    add_visit
)


def show_menu():
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_visits(visits):
    # Hiển thị toàn bộ lịch khám.
    for index, visit in enumerate(visits):
        doctor_code, time, patient_code = visit

        print(
            f"{index}. {doctor_code} | {time} | {patient_code}"
        )


def lookup_doctor(visits):
    # Nhập mã bác sĩ và kiểm tra dữ liệu.
    doctor_code = input("Mã bác sĩ: ").strip().upper()

    if not check_doctor_code(doctor_code):
        print("Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số")
        return

    # Sử dụng hai lần tìm kiếm nhị phân.
    start = first_position(visits, doctor_code)
    end = after_last(visits, doctor_code)

    if start == end:
        print(
            f"{doctor_code}: chưa có lượt khám "
            f"(vị trí chèn {start})"
        )
        return

    # Hiển thị các lượt khám của bác sĩ.
    for index in range(start, end):
        doctor, time, patient = visits[index]

        print(
            f"{index}. {doctor} | {time} | {patient}"
        )

    count = end - start

    print(
        f"{doctor_code}: {count} lượt khám, "
        f"từ vị trí {start} đến {end - 1}"
    )


def create_visit(visits):
    # Nhập thông tin lượt khám mới.
    doctor_code = input("Mã bác sĩ: ").strip().upper()
    time = input("Giờ khám: ").strip()
    patient_code = input("Mã bệnh nhân: ").strip().upper()

    # Thêm lượt khám.
    success, position, error = add_visit(
        visits,
        doctor_code,
        time,
        patient_code
    )

    if not success:
        print(f"Lỗi: {error}")
        return

    print(
        f"Đã thêm {doctor_code} lúc {time} "
        f"ở vị trí {position}"
    )


def main():
    # Khởi tạo lịch khám.
    visits = make_visits()

    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")

    while True:
        print("1. Xem lịch khám")
        print("2. Tra lượt khám của bác sĩ")
        print("3. Thêm lượt khám")
        print("4. Thoát")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_visits(visits)

        elif choice == "2":
            lookup_doctor(visits)

        elif choice == "3":
            create_visit(visits)

        elif choice == "4":
            print(
                f"Lịch có {len(visits)} lượt khám. Tạm biệt!"
            )
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 4")


if __name__ == "__main__":
    main()
