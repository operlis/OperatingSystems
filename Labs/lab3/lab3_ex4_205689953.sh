cd ~/lab3/Lyrics

wc -l *.txt | tail -1 | awk '{print $1}'
