cd ~/lab3/Lyrics
echo echo "I am executable number 1" > ShellScript1.sh
echo echo "I am executable number 2" > ShellScript2.sh
chmod +x ShellScript1.sh
chmod +x ShellScript2.sh

find . -type f -executable -exec ./{} \;
