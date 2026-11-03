@echo off

set /p UserName=Please Enter your name:


echo > log.txt
echo Name: %UserName%, Date: %DATE%, current time: %TIME% >> log.txt

echo Displaying content of the file "log.txt":
type log.txt

