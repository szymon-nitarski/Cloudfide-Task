# Task

Implementation of `add_virtual_column`, a function that returns a copy of a pandas DataFrame extended with a new column computed from an arithmetic expression over existing columns

## Usage

```python
import pandas
from solution import add_virtual_column

fruits_sales = pandas.DataFrame(
    {"name": ["banana", "apple"], "quantity": [10, 3], "price": [10, 1]}
)

sales_total = add_virtual_column(fruits_sales, "quantity * price", "total")
print(sales_total)
#      name  quantity  price  total
# 0  banana        10     10    100
# 1   apple         3      1      3
```

## Running the tests

```bash
pip install -r requirements.txt
python -m pytest test_virtual_column_1.py -v
```

## Project structure

```
solution.py             # add_virtual_column implementation
test_virtual_column_1.py  # unit tests
requirements.txt        # pandas, pytest
```
