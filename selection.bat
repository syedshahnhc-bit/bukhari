set /p str1=Enter your username
if %str1%==admin (echo You are admin) else (echo you are not admin)
set Names=Hector, Paul, Mia, Ana
for %%n in (%Names%) do echo %%n
pause