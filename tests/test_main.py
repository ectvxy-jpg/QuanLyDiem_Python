import unittest
from src.main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.5), 7.75)
        self.assertEqual(tinh_diem_trung_binh(10.0, 8.0), 9.0)
        with self.assertRaises(ValueError):
            tinh_diem_trung_binh(-1, 8.0)
        with self.assertRaises(ValueError):
            tinh_diem_trung_binh(8.0, 11)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.5), "Giỏi")
        self.assertEqual(xep_loai(7.0), "Khá")
        self.assertEqual(xep_loai(5.5), "Trung bình")
        self.assertEqual(xep_loai(4.0), "Yếu")


if __name__ == "__main__":
    unittest.main()
