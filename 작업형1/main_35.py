# 1.schoold_data.csv와 school_data_science.csv 파일을 '이름'을 기준으로 합치시오.
# 2.영어교사가 장선생이면서 사회교사가 오선생인 학생들을 필터링하시오.
# 3.필터링된 학생들의 수학 점수를 모두 더한 후 정수로 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df_school = pd.read_csv(f'{file_dir}/data/school_data.csv')
df_science = pd.read_csv(f'{file_dir}/data/school_data_science.csv')
