cd ~/lab3/Lyrics

wc -w *.txt | sort -n | tail -2 | head -1 | awk '{print $2}'
wc -w *.txt | sort -n | head -1 | awk '{print $2}'
