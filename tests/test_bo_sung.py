import csv
import json
import tempfile
import unittest
from pathlib import Path
from src.chuan_hoa_va_tong_hop import ngan_hang, chuan_hoa, tong_hop
from src.xu_ly_khao_sat import ghep_du_lieu

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'data/sample/xuat_mau'

class TestBoSung(unittest.TestCase):
    def test_FR01_dap_an_hop_le(self):
        self.assertEqual(len(ngan_hang()),12)

    def test_FR02_FR04_cung_ma_trong_thiet_ke(self):
        acts=json.loads((ROOT/'deploy/cau_hinh_khoa_hoc.json').read_text())['activities']
        self.assertEqual(acts[0]['idnumbers'],acts[2]['idnumbers'])
        self.assertEqual(set(acts[0]['idnumbers']),set(ngan_hang()))

    def test_FR03_dieu_kien_trong_thiet_ke(self):
        acts=json.loads((ROOT/'deploy/cau_hinh_khoa_hoc.json').read_text())['activities']
        self.assertEqual(acts[1]['requires'],['Phieu truoc'])
        self.assertEqual(acts[2]['requires'],['Bai hoc'])
        self.assertTrue((ROOT/acts[1]['content']).is_file())

    def test_FR05_chuan_hoa_noi_dung(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'normalized.csv'
            self.assertEqual(chuan_hoa(DATA/'truoc_noi_dung.csv',out),36)
            self.assertEqual(out.read_text(encoding='utf-8-sig'),(DATA/'truoc.csv').read_text(encoding='utf-8-sig'))

    def test_FR05_tu_choi_noi_dung_sai(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.csv';p.write_text('ma_gia,ma_cau,noi_dung\nP001,ATTT-PW-01,khong hop le\n')
            with self.assertRaises(ValueError):chuan_hoa(p,Path(d)/'out.csv')

    def test_FR06_tong_hop(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(tong_hop(DATA/'truoc.csv',DATA/'sau.csv',d),(26,31,36))
            for name in ['ghep.csv','diem_theo_ma.csv','tong_hop.csv']:
                with (Path(d)/name).open(encoding='utf-8-sig') as f:
                    self.assertFalse({'username','firstname','lastname','ho_ten','email'} & set(csv.DictReader(f).fieldnames))

    def test_NFR04_thieu_cung_cau_o_hai_tep(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                ghep_du_lieu(DATA/'sau_thieu_cau_LOI.csv',DATA/'sau_thieu_cau_LOI.csv',Path(d)/'out.csv')

    def test_FR07_NFR02_mau_tu_nguyen(self):
        text=(ROOT/'data/sample/MAU_DONG_Y.md').read_text(encoding='utf-8').lower()
        self.assertIn('từ chối',text);self.assertIn('tự nguyện',text)
