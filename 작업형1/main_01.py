# 1.'f5' 컬럼이 0이 아닌 데이터(행)를 구하시오.
# 2.앞에서 구한 데이터에 'views' 컬럼 결측치를 'views' 컬럼의 최솟값으로 채워주세요.
# 3.그리고 'views' 컬럼의 중앙값을 계산해 정수로 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(file_dir / "type1_data1.csv", usecols=["f5", "views"])

views = df.loc[df["f5"].ne(0), "views"]
views = views.fillna(views.min())

print(int(views.median()))