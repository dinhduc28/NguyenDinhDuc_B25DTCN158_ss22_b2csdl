
import unittest
import subprocess
import sys

from lich_kham import (
    make_visits,
    check_time,
    check_doctor_code,
    check_patient_code,
    first_position,
    after_last,
    find_doctor_visits,
    add_visit
)


class TestLichKham(unittest.TestCase):

    def setUp(self):
        self.visits = make_visits()

    # Mục 1: Kiểm tra dữ liệu và tìm kiếm nhị phân.

    def test_make_visits(self):
        self.assertEqual(len(self.visits), 8)

    def test_check_doctor_code(self):
        self.assertTrue(check_doctor_code("BS104"))
        self.assertTrue(check_doctor_code("bs104"))
        self.assertFalse(check_doctor_code("BS10"))
        self.assertFalse(check_doctor_code("BS1234"))

    def test_check_patient_code(self):
        self.assertTrue(check_patient_code("BN2001"))
        self.assertTrue(check_patient_code("bn2001"))
        self.assertFalse(check_patient_code("BN200"))
        self.assertFalse(check_patient_code("BN12345"))

    def test_check_time(self):
        self.assertTrue(check_time("07:00"))
        self.assertTrue(check_time("12:30"))
        self.assertTrue(check_time("17:00"))
        self.assertFalse(check_time("06:59"))
        self.assertFalse(check_time("17:01"))
        self.assertFalse(check_time("25:00"))
        self.assertFalse(check_time("08:60"))
        self.assertFalse(check_time("8:00"))

    def test_first_position(self):
        self.assertEqual(first_position(self.visits, "BS101"), 0)
        self.assertEqual(first_position(self.visits, "BS104"), 2)
        self.assertEqual(first_position(self.visits, "BS105"), 5)
        self.assertEqual(first_position(self.visits, "BS100"), 0)
        self.assertEqual(first_position(self.visits, "BS120"), 8)

    def test_after_last(self):
        self.assertEqual(after_last(self.visits, "BS101"), 2)
        self.assertEqual(after_last(self.visits, "BS104"), 5)
        self.assertEqual(after_last(self.visits, "BS112"), 8)
        self.assertEqual(after_last(self.visits, "BS105"), 5)
        self.assertEqual(after_last(self.visits, "BS120"), 8)

    def test_find_doctor_visits(self):
        self.assertEqual(
            find_doctor_visits(self.visits, "BS104"),
            (2, 5)
        )

        self.assertEqual(
            find_doctor_visits(self.visits, "BS105"),
            (5, 5)
        )

    # Mục 2: Kiểm tra thêm lượt khám.

    def test_add_visit_middle(self):
        success, position, error = add_visit(
            self.visits, "BS104", "09:00", "BN2010"
        )

        self.assertTrue(success)
        self.assertEqual(position, 3)
        self.assertIsNone(error)

        self.assertEqual(
            self.visits[3],
            ("BS104", "09:00", "BN2010")
        )

    def test_add_visit_earliest(self):
        success, position, error = add_visit(
            self.visits, "BS104", "07:30", "BN2011"
        )

        self.assertTrue(success)
        self.assertEqual(position, 2)

    def test_add_visit_latest(self):
        success, position, error = add_visit(
            self.visits, "BS104", "16:00", "BN2012"
        )

        self.assertTrue(success)
        self.assertEqual(position, 5)

    def test_add_visit_new_doctor(self):
        success, position, error = add_visit(
            self.visits, "BS105", "08:00", "BN2013"
        )

        self.assertTrue(success)
        self.assertEqual(position, 5)

    def test_add_duplicate(self):
        old_length = len(self.visits)

        success, position, error = add_visit(
            self.visits, "BS104", "08:30", "BN2014"
        )

        self.assertFalse(success)
        self.assertIsNone(position)
        self.assertEqual(
            error,
            "Bác sĩ BS104 đã có lịch lúc 08:30"
        )
        self.assertEqual(len(self.visits), old_length)

    def test_add_invalid_data(self):
        success, position, error = add_visit(
            self.visits, "BS10", "08:00", "BN2001"
        )

        self.assertFalse(success)
        self.assertEqual(
            error,
            "Mã bác sĩ phải có dạng BS và 3 chữ số"
        )

        success, position, error = add_visit(
            self.visits, "BS104", "18:00", "BN2001"
        )

        self.assertFalse(success)
        self.assertEqual(
            error,
            "Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00"
        )

        success, position, error = add_visit(
            self.visits, "BS104", "08:00", "BN200"
        )

        self.assertFalse(success)
        self.assertEqual(
            error,
            "Mã bệnh nhân phải có dạng BN và 4 chữ số"
        )

    # Mục 3: Kiểm tra lịch rỗng và dữ liệu lớn.

    def test_empty_visits(self):
        visits = []

        self.assertEqual(first_position(visits, "BS104"), 0)
        self.assertEqual(after_last(visits, "BS104"), 0)

        success, position, error = add_visit(
            visits, "BS104", "08:00", "BN2001"
        )

        self.assertTrue(success)
        self.assertEqual(position, 0)

    def test_large_data(self):
        visits = []

        for doctor_number in range(100, 300):
            doctor_code = f"BS{doctor_number:03d}"

            for index in range(1000):
                hour = 7 + index // 600
                minute = index % 60

                time = f"{hour:02d}:{minute:02d}"

                visits.append(
                    (doctor_code, time, f"BN{index:04d}")
                )

        # Kiểm tra 20.000 lần tìm kiếm.
        for _ in range(20000):
            start = first_position(visits, "BS150")
            end = after_last(visits, "BS150")

            self.assertEqual(end - start, 1000)

    # Mục 4: Tự chạy main.py và kiểm tra đầu ra.

    def test_main_output(self):
        user_input = "\n".join([
            "1",
            "2", "BS104",
            "2", "bs101",
            "2", "BS105",
            "2", "BS100",
            "2", "BS120",
            "2", "BS10",
            "3", "BS104", "09:00", "BN2010",
            "3", "BS104", "08:30", "BN2011",
            "3", "BS10", "08:00", "BN2001",
            "3", "BS104", "18:00", "BN2001",
            "3", "BS104", "09:00", "BN200",
            "9",
            "4"
        ]) + "\n"

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            capture_output=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)

        expected_messages = [
            "0. BS101 | 08:00 | BN2001",
            "BS104: 3 lượt khám, từ vị trí 2 đến 4",
            "BS101: 2 lượt khám, từ vị trí 0 đến 1",
            "BS105: chưa có lượt khám (vị trí chèn 5)",
            "BS100: chưa có lượt khám (vị trí chèn 0)",
            "BS120: chưa có lượt khám (vị trí chèn 8)",
            "Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số",
            "Đã thêm BS104 lúc 09:00 ở vị trí 3",
            "Lỗi: Bác sĩ BS104 đã có lịch lúc 08:30",
            "Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00",
            "Lỗi: Mã bệnh nhân phải có dạng BN và 4 chữ số",
            "Lỗi: Vui lòng chọn chức năng từ 1 đến 4",
            "Lịch có 9 lượt khám. Tạm biệt!"
        ]

        for message in expected_messages:
            self.assertIn(message, output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
