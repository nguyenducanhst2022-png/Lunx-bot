# Quy trinh clean-root

## Muc dich
Don dep cac file lac o thu muc goc theo hai quy tac tai `.ai/rules/docs-placement.md` va `.ai/rules/asset-placement.md`, khong lam mat du lieu hoac pha vo tham chieu.

## Cac buoc bat buoc

1. **Kiem ke:** quet thu muc goc va doi chieu tung file/thu muc voi danh sach ngoai le trong `.ai/rules/asset-placement.md`. Ghi ro muc nao la ngoai le, muc nao la file lac; khong suy doan rang file la rac chi dua tren ten.
2. **Doc va de xuat:** doc so bo tung file lac. Lap bang de xuat gom: ten/duong dan cu, tom tat noi dung trong mot dong, thu muc dich, ten moi theo kebab-case khong dau. Doi voi file Markdown, chon nhom trong `docs/`; voi cac loai khac, ap dung quy tac asset.
3. **DUNG VA CHO DUYET:** trinh bay danh sach de xuat va dung hoan toan. Khong di chuyen, doi ten, sua tham chieu hoac xoa bat ky file nao cho den khi nguoi dung phe duyet ro rang. Im lang, dong y chung chung hoac khong phan hoi khong duoc xem la chap thuan.
4. **Thuc hien sau phe duyet:** chi thuc hien cac muc da duoc duyet. Neu la Git repository, dung `git mv`; neu khong phai Git repository, dung thao tac di chuyen tuong duong va bao cao ro. Khong ghi de dich da ton tai.
5. **Cap nhat tham chieu:** tim va cap nhat tat ca duong dan/tham chieu den vi tri cu trong source, config, script, workflow va tai lieu. Kiem tra lai cac tham chieu sau khi sua.
6. **Cap nhat muc luc:** voi moi tai lieu Markdown moi duoc chuyen vao `docs/`, them ngay mot dong mo ta vao `docs/README.md`.
7. **Xac minh:** chay `python3 -I scripts/check-root.py`, kiem tra diff/status va xac nhan thu muc goc da sach. Bao cao file da chuyen, tham chieu da sua, kiem thu va moi muc con ton tai.

## Dieu kien dung
Neu khong doc duoc file, khong ro noi dung/dich, co xung dot ten, tham chieu khong the cap nhat an toan, hoac ket qua kiem tra that bai, dung tai muc do va hoi nguoi dung. Tuyet doi khong tu y xoa file.
