"""Booking API 示例（Booking API in Python）。

  python main.py search Tokyo --out hotels.csv          # 搜住宿 / search stays
  python main.py hotel "<酒店链接>" --out hotel.json    # 住宿资料 / property detail
  python main.py reviews "<酒店链接>" --out reviews.csv # 住客点评 / reviews
  python main.py prices "<酒店链接>" --out prices.csv   # 房型价格 / room prices
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按目的地搜住宿 / search stays")
    s.add_argument("keyword")
    s.add_argument("--check-in", help="入住日期 YYYY-MM-DD / check-in date")
    s.add_argument("--check-out", help="退房日期 YYYY-MM-DD / check-out date")
    h = sub.add_parser("hotel", help="住宿资料 / one property")
    h.add_argument("url")
    r = sub.add_parser("reviews", help="住客点评 / guest reviews")
    r.add_argument("url")
    pr = sub.add_parser("prices", help="房型和价格 / rooms and prices")
    pr.add_argument("url")
    for x in (s, h, r, pr):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"check_in": a.check_in} if a.check_in else {}), **({"check_out": a.check_out} if a.check_out else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "hotel":
        rows, charged = fetch("profile", {"url": a.url})
    elif a.cmd == "reviews":
        rows, charged = fetch("reviews", {"url": a.url})
    else:
        rows, charged = fetch("prices", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
