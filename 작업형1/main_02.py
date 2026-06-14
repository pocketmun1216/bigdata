# 1.'subscribed' 컬럼에서 가장 빈도수가 많은 날짜를 구하시오
# 2.앞에서 구한 날짜의 일(day) 값을 정수로 구하시오

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent

df = pd.read_csv(file_dir / "data/type1_data1.csv",
    usecols=["subscribed"]
)["subscribed"]

most_date = df.value_counts(sort=False).idxmax()

print(pd.to_datetime(most_date).day)