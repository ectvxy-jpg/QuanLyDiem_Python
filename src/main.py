import csv
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "data", "sinhvien.csv")
REPORT_PATH = os.path.join(BASE_DIR, "result", "baocao.txt")


def tinh_diem_trung_binh(diem_python, diem_csdl):
    for mon, d in (("Điểm Python", diem_python), ("Điểm CSDL", diem_csdl)):
        if isinstance(d, bool) or not isinstance(d, (int, float)):
            raise ValueError(f"{mon} không hợp lệ.")
        if d < 0 or d > 10:
            raise ValueError(f"{mon} ({d}) phải nằm trong khoảng 0 đến 10.")
    return round((diem_python + diem_csdl) / 2, 2)


def xep_loai(diem_tb):
    if isinstance(diem_tb, bool) or not isinstance(diem_tb, (int, float)) or diem_tb < 0 or diem_tb > 10:
        raise ValueError("Điểm trung bình không hợp lệ.")
    if diem_tb >= 8.0:
        return "Giỏi"
    if diem_tb >= 6.5:
        return "Khá"
    if diem_tb >= 5.0:
        return "Trung bình"
    return "Yếu"


def doc_du_lieu(duong_dan=CSV_PATH):
    if not os.path.exists(duong_dan):
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {duong_dan}")

    ds_sv = []
    with open(duong_dan, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for dong, row in enumerate(reader, start=2):
            ma_sv = (row.get("ma_sv") or "").strip()
            ho_ten = (row.get("ho_ten") or "").strip()
            try:
                d_py = float((row.get("diem_python") or "").strip())
                d_csdl = float((row.get("diem_cSDL") or "").strip())
            except ValueError as err:
                raise ValueError(f"Dòng {dong} ({ma_sv}): Điểm không hợp lệ.") from err

            dtb = tinh_diem_trung_binh(d_py, d_csdl)
            ds_sv.append({
                "ma_sv": ma_sv,
                "ho_ten": ho_ten,
                "diem_python": d_py,
                "diem_csdl": d_csdl,
                "diem_tb": dtb,
                "xep_loai": xep_loai(dtb),
            })
    return ds_sv


def main(duong_dan=CSV_PATH, report_path=REPORT_PATH):
    try:
        ds_sv = doc_du_lieu(duong_dan)
        if not ds_sv:
            print("Danh sách sinh viên trống.")
            return 0

        print(f"{'Mã SV':<8} | {'Họ tên':<16} | {'Python':<7} | {'CSDL':<7} | {'Điểm TB':<8} | {'Xếp loại':<10}")
        print("-" * 70)
        for sv in ds_sv:
            print(f"{sv['ma_sv']:<8} | {sv['ho_ten']:<16} | {sv['diem_python']:<7.2f} | {sv['diem_csdl']:<7.2f} | {sv['diem_tb']:<8.2f} | {sv['xep_loai']:<10}")

        top_sv = max(ds_sv, key=lambda x: x["diem_tb"])
        print(f"\nSinh viên điểm TB cao nhất: {top_sv['ho_ten']} ({top_sv['ma_sv']}) - {top_sv['diem_tb']:.2f} ({top_sv['xep_loai']})")

        os.makedirs(os.path.dirname(report_path), exist_ok=True)
        with open(report_path, mode="w", encoding="utf-8") as out:
            out.write("BÁO CÁO KẾT QUẢ HỌC TẬP\n")
            out.write(f"Tổng số sinh viên: {len(ds_sv)}\n")
            out.write(f"Điểm trung bình cao nhất: {top_sv['diem_tb']:.2f}\n")
            out.write(f"Sinh viên đạt kết quả cao nhất: {top_sv['ho_ten']} ({top_sv['ma_sv']})\n")
        return 0
    except (FileNotFoundError, ValueError) as e:
        print(f"Lỗi: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
