"""Chuan hoa bang trung gian (ma_gia, ma_cau, noi_dung) va thong ke mau."""
import argparse
import csv
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from src.xu_ly_khao_sat import XML, ghep_du_lieu, doc_csv


def ngan_hang():
    bank = {}
    for q in ET.parse(XML).getroot().findall('question'):
        if q.get('type') != 'multichoice':
            continue
        code = q.findtext('idnumber')
        answers = q.findall('answer')
        if not code or code in bank or len(answers) != 4:
            raise ValueError('Ngan hang cau hoi khong hop le')
        texts = [(a.findtext('text') or '').strip() for a in answers]
        correct = [chr(65+i) for i,a in enumerate(answers) if a.get('fraction') == '100']
        if len(set(texts)) != 4 or not all(texts) or len(correct) != 1:
            raise ValueError('Dap an khong hop le: ' + code)
        bank[code] = (dict(zip(texts, 'ABCD')), correct[0])
    if len(bank) != 12:
        raise ValueError('Can du 12 cau')
    return bank


def ghi_csv(path, fields, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(fields)
        w.writerows(rows)


def chuan_hoa(source, output):
    """Nhan CSV trung gian da gan ma gia; khong nhan username hay ho ten."""
    bank = ngan_hang()
    rows, seen = [], set()
    with open(source, encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if set(reader.fieldnames or []) != {'ma_gia','ma_cau','noi_dung'}:
            raise ValueError('Can dung 3 cot ma_gia, ma_cau, noi_dung')
        for row in reader:
            p, q, text = [(row[k] or '').strip() for k in ('ma_gia','ma_cau','noi_dung')]
            if not re.fullmatch(r'P[0-9]+', p) or q not in bank or text not in bank[q][0] or (p,q) in seen:
                raise ValueError('Du lieu khong hop le tai dong ' + str(reader.line_num))
            seen.add((p,q))
            rows.append((p,q,bank[q][0][text]))
    if not rows:
        raise ValueError('Tep rong')
    ghi_csv(output, ['ma_gia','ma_cau','phuong_an'], rows)
    return len(rows)


def tong_hop(truoc, sau, folder):
    folder = Path(folder)
    n = ghep_du_lieu(truoc, sau, folder/'ghep.csv')
    bank = ngan_hang()
    pre, post = doc_csv(truoc), doc_csv(sau)
    people = sorted({p for p,q in pre})
    scores = []
    for p in people:
        a = sum(pre[p,q] == bank[q][1] for q in bank)
        b = sum(post[p,q] == bank[q][1] for q in bank)
        scores.append((p,a,b,b-a))
    ghi_csv(folder/'diem_theo_ma.csv', ['ma_gia','diem_truoc','diem_sau','chenh_lech'], scores)
    a, b = sum(r[1] for r in scores), sum(r[2] for r in scores)
    ghi_csv(folder/'tong_hop.csv', ['so_ma_gia','so_cau_tra_loi','dung_truoc','dung_sau','ty_le_truoc_pct','ty_le_sau_pct'], [(len(people),n,a,b,round(a/n*100,2),round(b/n*100,2))])
    return a,b,n


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Chuan hoa hoac tong hop du lieu G2')
    sub = parser.add_subparsers(dest='lenh',required=True)
    p = sub.add_parser('chuan-hoa'); p.add_argument('source'); p.add_argument('output')
    p = sub.add_parser('tong-hop'); p.add_argument('truoc'); p.add_argument('sau'); p.add_argument('folder')
    args = parser.parse_args()
    try:
        if args.lenh == 'chuan-hoa':
            print('Da chuan hoa', chuan_hoa(args.source,args.output), 'dong')
        else:
            a,b,n = tong_hop(args.truoc,args.sau,args.folder)
            print(f'Du lieu gia lap: truoc {a}/{n}; sau {b}/{n}. Khong ket luan hieu qua.')
    except (ValueError,OSError) as e:
        print('Loi:',e)
        raise SystemExit(1)
