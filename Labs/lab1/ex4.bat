@echo off

set /p num=Please enter a number to calculate factorial:
set /a count=1
set /a res=1

:loop
set /a res=%res%*(%res%+1)
set /a count=%count%+1
if %count% lss %num% goto loop

echo The factorial of the given number %num% is: %res%