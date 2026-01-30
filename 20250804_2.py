#第14堂的開頭
import pandas as pd
euro12=pd.read_csv('Data/Euro2012_stats.csv')


print(euro12)
print(euro12.info())
print(euro12.describe())

#%%

#只想要分析這四個欄位的資料
discipline = euro12[['Team', 'Yellow Cards', 'Red Cards','Goals']]
print(discipline)

#依紅牌數作由大到小排序
team_Red_cards = discipline.sort_values('Red Cards',ascending=False)
print(team_Red_cards)


#依黃牌數作由大到小排序
team_Yellow_cards = discipline.sort_values('Yellow Cards',ascending=False)
print(team_Yellow_cards)

#依紅牌作主要排序，黃牌做次要排序，由大到小排序
discipline_sort_values = discipline.sort_values(['Red Cards', 'Yellow Cards'], ascending=False)
print(discipline_sort_values)


#16個隊伍黃牌數的平均值
print(discipline['Yellow Cards'].mean())

# 16 個隊伍黃牌數的平均值(取到小數點2位)
print(round(discipline['Yellow Cards'].mean(), 2))

# 16 個隊伍黃牌數的平均值(取到整位數)
print(round(discipline['Yellow Cards'].mean()))

# 從euro12的dataframe裡選取Team欄位的資料
team_data1 = euro12['Team']
print(team_data1)

# 從euro12的dataframe裡選取Team欄位的資料
team_data2 = euro12.Team
print(team_data2)


#找出特定隊伍名稱
print(euro12[euro12.Team.str.startswith('S')])
