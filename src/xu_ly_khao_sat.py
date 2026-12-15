import argparse
import csv
import re
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
XML = ROOT / 'data/sample/ngan_hang_cau_hoi_moodle.xml'


def danh_sach_cau():
    return {q.findtext('idnumber') for q in ET.parse(XML).getroot().findall('question')
            if q.get('type') == 'multichoice'}


def doc_csv(path):
    data = {}
    with open(path, encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if set(reader.fieldnames or []) != {'ma_gia', 'ma_cau', 'phuong_an'}:
            raise ValueError('CSV can dung 3 cot ma_gia, ma_cau, phuong_an')
        for row in reader:
            p, q, a = [(row[k] or '').strip() for k in ('ma_gia', 'ma_cau', 'phuong_an')]
            if not re.fullmatch(r'P[0-9]+', p) or not q or a not in ('A', 'B', 'C', 'D'):
                raise ValueError('Du lieu sai tai dong ' + str(reader.line_num))
            if (p, q) in data:
                raise ValueError('Trung cap ma: ' + str((p, q)))
            data[p, q] = a
    if not data:
        raise ValueError('Tep rong')
    return data


def ghep_du_lieu(file_truoc, file_sau, file_xuat):
    truoc, sau = doc_csv(file_truoc), doc_csv(file_sau)
    if truoc.keys() != sau.keys():
        raise ValueError('Khac bo cau/nguoi: thieu o sau ' + str(sorted(truoc.keys()-sau.keys()))
                         + '; thieu o truoc ' + str(sorted(sau.keys()-truoc.keys())))
    ids = danh_sach_cau()
    for p in {p for p, q in truoc}:
        if {q for person, q in truoc if person == p} != ids:
            raise ValueError('Khong du bo cau chuan: ' + p)
    path = Path(file_xuat)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ma_gia', 'ma_cau', 'truoc', 'sau'])
        for p, q in sorted(truoc):
            writer.writerow([p, q, truoc[p,q], sau[p,q]])
    return len(truoc)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Ghep du lieu khao sat truoc/sau')
    parser.add_argument('truoc')
    parser.add_argument('sau')
    parser.add_argument('--output', default='data/ket_qua/ghep_truoc_sau.csv')
    args = parser.parse_args()
    try:
        print('Da ghep thanh cong', ghep_du_lieu(args.truoc, args.sau, args.output), 'dong.')
    except (ValueError, OSError) as e:
        print('Loi:', e)
        raise SystemExit(1)
