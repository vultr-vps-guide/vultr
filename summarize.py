#!/usr/bin/env python3
"""汇总 data/ 里每一轮测试：每个运营商延迟最低的 5 个机房。

用法：python3 summarize.py            汇总全部
      python3 summarize.py 东京 首尔  只看这几个机房，三家运营商并排
只用 Python 自带的库。超时的测试点没算进平均值，“超时率%”一列单独给出。
"""
import csv, glob, os, sys

here = os.path.dirname(os.path.abspath(__file__))
pick = sys.argv[1:]
for path in sorted(glob.glob(os.path.join(here, 'data', '*.csv'))):
    rows = list(csv.DictReader(open(path, encoding='utf-8')))
    print('==', os.path.basename(path), f'（{len(rows)} 行）')
    if pick:
        for room in pick:
            got = [r for r in rows if r['机房'] == room]
            if got:
                print(f"  {room}：" + '，'.join(f"{r['运营商']} {r['平均ms']} 毫秒（超时 {r['超时率%']}%）" for r in got))
        continue
    for carrier in ('电信', '联通', '移动'):
        best = sorted((r for r in rows if r['运营商'] == carrier), key=lambda r: int(r['平均ms']))[:5]
        print(f"  {carrier}：" + '，'.join(f"{r['机房']} {r['平均ms']}" for r in best))
