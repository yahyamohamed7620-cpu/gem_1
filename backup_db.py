#!/usr/bin/env python3
"""نسخة احتياطية يومية لقاعدة البيانات — تُشغَّل كمهمة مجدولة على PythonAnywhere.
بتنسخ ecomerg.db لمجلد backups/ باسم فيه التاريخ، وبتحتفظ بآخر 14 نسخة بس."""
import os
import glob
import shutil
import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "ecomerg.db")
BDIR = os.path.join(BASE, "backups")
KEEP = 14

def main():
    if not os.path.exists(DB):
        print("no database found at", DB)
        return
    os.makedirs(BDIR, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    dest = os.path.join(BDIR, f"ecomerg-{ts}.db")
    shutil.copy2(DB, dest)
    print("backup created:", dest)
    files = sorted(glob.glob(os.path.join(BDIR, "ecomerg-*.db")))
    for f in files[:-KEEP]:
        try:
            os.remove(f)
            print("pruned old backup:", f)
        except OSError:
            pass


def backup_if_stale():
    """ينشئ نسخة احتياطية مرة واحدة في اليوم فقط (يُستدعى عند إقلاع الموقع).
    حل مجاني بديل عن الجدولة المدفوعة — آمن ولا يعطّل التشغيل لو فشل."""
    try:
        if not os.path.exists(DB):
            return
        os.makedirs(BDIR, exist_ok=True)
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        if glob.glob(os.path.join(BDIR, f"ecomerg-{today}_*.db")):
            return  # فيه نسخة النهاردة خلاص
        main()
    except Exception as e:
        print("auto-backup skipped:", e)


if __name__ == "__main__":
    main()
