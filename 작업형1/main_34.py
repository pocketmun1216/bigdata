# 1.주어진 두 csv 파일(school_data.csv와 school_data_science.csv)을 학생 순서를 기준으로 병합하시오.
# (단, 두파일의 학생 순서는 동일하다)
# 2.학생별로 수학,영어,국어,과학 점수의 평균을 구하시오
# 3.평균 점수가 60점 이상인 인원 수를 계산하시오

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df_school = pd.read_csv(f'{file_dir}/data/school_data.csv')
df_science = pd.read_csv(f'{file_dir}/data/school_data_science.csv')

print(df_school.head())

print(df_science.head())
