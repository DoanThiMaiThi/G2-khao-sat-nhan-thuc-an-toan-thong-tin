"""Tao 3 tai khoan lab voi mat khau ngau nhien; file sinh ra giu noi bo."""
import csv
import secrets
from pathlib import Path

if __name__ == '__main__':
    folder = Path(__file__).resolve().parents[1] / 'data' / 'noi_bo'
    folder.mkdir(parents=True, exist_ok=True)
    with (folder/'tai_khoan_gia_lap.csv').open('x',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['username','password','firstname','lastname','email'])
        for i in range(1,4):
            w.writerow([f'ks{i:02}', 'Lab!A9'+secrets.token_urlsafe(12),'Nguoi tham gia',f'KS{i:02}',f'ks{i:02}@lab.invalid'])
    with (folder/'anh_xa_ma_gia_NOI_BO.csv').open('x',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['username','ma_gia'])
        for i in range(1,4): w.writerow([f'ks{i:02}',f'P{i:03}'])
    print('Da tao tep tai khoan va anh xa noi bo. Khong commit.')
