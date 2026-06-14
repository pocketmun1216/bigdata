import pandas as pd
import numpy as np
from pathlib import Path

# 1.각 행에서 판매수량과 단가를 이용하여 매출액을 계산하시오.
# 2.요일을 평일과 주말로 구분하고, 매장별 평일과 주말 매출액 합계를 구하시오.
# 3.매장별 평일과 주말 매출액 차이를 절대값으로 구하시오. 이후, 모든 매장 중 가장 큰 절대값 차이를 찾으시오.

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(file_dir / "store_sales.csv")

df['sales_revenue'] = df['판매수량'] * df['단가']
df['구분'] = df['요일'].map({
    '월':'평일',
    '화':'평일',
    '수':'평일',
    '목':'평일',
    '금':'평일',
    '토':'주말',
    '일':'주말',
})

df = df.groupby(['매장코드', '구분'])['sales_revenue'].sum().unstack(fill_value=0)
df = df.reindex(columns=['평일', '주말'], fill_value=0)
df['차이'] = (df['평일'] - df['주말']).abs()

max_val = df['차이'].max()
max_store = df['차이'].idxmax()

print(df)

#sum_weekday = df[df['구분'] == '평일']['sales_revenue'].sum()
#sum_weekend = df[df['구분'] == '주말']['sales_revenue'].sum()
