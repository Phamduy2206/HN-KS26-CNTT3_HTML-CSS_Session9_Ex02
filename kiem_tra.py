"""Phần 8 - kiểm các quy tắc chung của môn trên trang do AI sinh (index.html và css/style.css nằm cạnh tệp này).
    python kiem_tra.py
    python kiem_tra.py duong/dan/index.html

Script chỉ kiểm quy tắc chung áp dụng cho mọi trang có tệp CSS của môn; nó không biết yêu cầu bạn Thảo đã gửi, không biết
trang trông thế nào, không đo vị trí thật của phần tử, không cuộn trang. Kết quả của script là một trong bốn nguồn bằng chứng
của bài, cùng với trình kiểm W3C (HTML và CSS), DevTools (ngăn Styles, Computed, hình hộp, đo vị trí khi cuộn) và việc so
trang với yêu cầu ở chế độ thiết bị 390 px.
"""
import sys
from pathlib import Path

_goc = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_goc / ("tools" if (_goc / "tools").is_dir() else "cong_cu")))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py. Giữ nguyên thư mục tools nằm cạnh thư mục practice-lab.")

k = BaiKiemCss(__file__, "Bài tập Session 08, phần 8 (trang do AI sinh)", mac_dinh="index.html")
k.bo_khung()
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.dan_y()
k.mot_main()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_anh_va_lien_ket()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.ten_lop_quy_uoc()
k.css_reset()
k.kiem_tep_css_s08()
k.co_chu_rem()
k.mau_hex()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.ket_luan()
