"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys

from quet_pii import quet


class KhoPhien:
    def __init__(self) -> None:
        # Chỉ giữ trong bộ nhớ, không ghi ra đĩa. Thẻ là loại + số thứ tự trong phiên, không suy ra từ giá trị hay băm.
        self._the_cua: dict[str, dict[tuple[str, str], str]] = {}   # phien -> {(loai, gia_tri): the}
        self._gia_tri_cua: dict[str, dict[str, str]] = {}           # phien -> {the: gia_tri}
        self._dem: dict[str, dict[str, int]] = {}                   # phien -> {loai: số thẻ đã cấp}

    def che(self, phien: str, van_ban: str) -> str:
        """Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        the_cua = self._the_cua.setdefault(phien, {})
        gia_tri_cua = self._gia_tri_cua.setdefault(phien, {})
        dem = self._dem.setdefault(phien, {})
        tim = quet(van_ban)
        for loai, gt in tim:
            if (loai, gt) not in the_cua:
                dem[loai] = dem.get(loai, 0) + 1
                the = f"<{loai}_{dem[loai]}>"
                the_cua[(loai, gt)] = the
                gia_tri_cua[the] = gt
        # Thay giá trị dài trước để một giá trị chứa giá trị khác không bị thay dở.
        for loai, gt in sorted(set(tim), key=lambda x: -len(x[1])):
            van_ban = van_ban.replace(gt, the_cua[(loai, gt)])
        return van_ban

    def mo(self, phien: str, van_ban: str) -> str:
        """Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        bang = self._gia_tri_cua.get(phien, {})
        return re.sub(r"<[A-Z_]+_\d+>", lambda m: bang.get(m.group(0), m.group(0)), van_ban)

    def dong(self, phien: str) -> None:
        """Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        for bang in (self._the_cua, self._gia_tri_cua, self._dem):
            bang.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
