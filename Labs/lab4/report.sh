cd ~/lab3/Lyrics

NumOfArguments=$#

if [ "$NumOfArguments" -eq 0 ]; then
	echo "Usage: ./report.sh word"
	exit
fi

total=0

for file in *.txt; do
	wordCount=$(grep -oi $1 $file | wc -l)
	total=$((total + wordCount))
	echo "$file: $wordCount"
done

echo "Total: $total"


