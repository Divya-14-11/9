import sqlite3
import pandas as p

database='basketball.sqlite'

c=sqlite3.connect(database)

print("database opened")

# PRINT ALL TABLES

tables = p.read_sql("""
select *
from sqlite_master
where type='table'
""",c)

print(tables)

# PRINT PLAYER TABLE

player = p.read_sql("""
select *
from Player
""",c)

print(player)

# PLAYER TABLE COLUMNS

player_columns = p.read_sql("""
select name
from pragma_table_info('Player')
""",c)

print(player_columns)

# PRINT PLAYER_SALARY TABLE

player_salary = p.read_sql("""
select *
from Player_Salary
""",c)

print(player_salary)

# PLAYER_SALARY TABLE COLUMNS

salary_columns = p.read_sql("""
select name
from pragma_table_info('Player_Salary')
""",c)

print(salary_columns)

# JOIN Player AND Player_Salary TABLES

join_query = p.read_sql("""
select distinct
p.team_name,
p.player_name,
ps.value,
p.is_active
from Player p
inner join Player_Salary ps
on p.team_name = ps.team_name
""",c)

print(join_query)