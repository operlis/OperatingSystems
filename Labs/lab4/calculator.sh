echo "Please enter two numbers:"
read number1
read number2

echo "Please choose an operation (Addition/Subtraction/Multiplication/Division):"
read operation

if [ "$operation" == "Addition" ]; then
	result=$((number1+number2))
	echo "Addition of $number1 with $number2 is: $result"
	
elif [ "$operation" == "Subtraction" ]; then
	result=$((number1-number2))
	echo "Subtraction of $number1 with $number2 is: $result"
	
elif [ "$operation" == "Multiplication" ]; then
	result=$((number1*number2))
	echo "Multiplication of $number1 with $number2 is: $result"
	
elif [ "$operation" == "Division" ]; then
	if [ "$number2" -eq 0 ]; then 
		echo "YOU CANNOT DEVIDE BY 0!!!!"
	else
		result=$((number1/number2))
		echo "Division of $number1 with $number2 is: $result"		
	
	fi	
fi
	




