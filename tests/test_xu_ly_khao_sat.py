import csv
import tempfile
import unittest
from pathlib import Path
from src.xu_ly_khao_sat import ghep_du_lieu, danh_sach_cau

ROOT = Path(__file__).resolve().parents[1] / 'data/sample/xuat_mau'

class TestG2(unittest.TestCase):
    def test_FR01_12_ma_cau(self):
        self.assertEqual(len(danh_sach_cau()), 12)

    def test_FR05_ghep_36_dong(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'out.csv'
            self.assertEqual(ghep_du_lieu(ROOT/'truoc.csv', ROOT/'sau.csv', output), 36)
            with output.open(encoding='utf-8-sig') as f:
                self.assertEqual(len(list(csv.DictReader(f))), 36)

    def test_FR06_khong_co_ten(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'out.csv'
            ghep_du_lieu(ROOT/'truoc.csv', ROOT/'sau.csv', output)
            with output.open(encoding='utf-8-sig') as f:
                self.assertEqual(csv.DictReader(f).fieldnames, ['ma_gia','ma_cau','truoc','sau'])

    def test_NFR04_thieu_cau(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'out.csv'
            with self.assertRaises(ValueError):
                ghep_du_lieu(ROOT/'truoc.csv', ROOT/'sau_thieu_cau_LOI.csv', output)
            self.assertFalse(output.exists())
