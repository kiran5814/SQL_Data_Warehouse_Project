"""Check the six source extracts without a SQL Server installation."""
import csv, re
from pathlib import Path

root = Path(__file__).resolve().parent
loader = (root/'scripts/bronze/proc_load_bronze.sql').read_text(encoding='utf8')
paths = re.findall(r"FROM '([^']+\.csv)'", loader)
expected = {'cust_info.csv':18494, 'prd_info.csv':397, 'sales_details.csv':60398,
            'CUST_AZ12.csv':18484, 'LOC_A101.csv':18484, 'PX_CAT_G1V2.csv':37}
assert len(paths) == 6
for path in paths:
    file = root / path.split('SQL_Data_Warehouse_Project\\')[1].replace('\\','/')
    with file.open(encoding='utf-8-sig', newline='') as stream:
        rows = csv.reader(stream)
        width = len(next(rows))
        count = 0
        for row in rows:
            assert len(row) == width, (file.name, count+2)
            count += 1
    assert count == expected.pop(file.name)
    print(file.name, count)
assert not expected
