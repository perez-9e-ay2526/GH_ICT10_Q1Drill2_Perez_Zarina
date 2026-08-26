# Arithmetic Operations

from pyscript import display, document


#Addition Operation
def adding_numbers(e):

    # clearing previous output 
    document.getElementById('result').innerHTML = ""

    # gets the input of user
    number1 = float(document.getElementById('num1').value) 
    number2 = float(document.getElementById('num2').value)

    # operates
    sum = number1 + number2

    # displays function
    display(f'The sum of {number1} and {number2} is {sum}', target='result')

    document.getElementById('result').innerHTML=f'The sum of {number1} and {number2} is <b>{sum}</b>'

#Subtraction Operation
def subtracting_numbers(e):

    # clearing previous output 
    document.getElementById('result').innerHTML = ""

    # gets the input of user
    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    # operates
    difference = number1 - number2

    # displays function
    display(f'The difference of {number1} and {number2} is {difference}', target='result')

    document.getElementById('result').innerHTML=f'The difference of {number1} and {number2} is <b>{difference}</b>'

#Multiplication Operation
def multiplying_numbers(e):

    # clearing previous output  
    document.getElementById('result').innerHTML = ""

    # gets the input of user
    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    # operates
    product = number1 * number2

    # displays function
    display(f'The product of {number1} and {number2} is {product}', target='result')

    document.getElementById('result').innerHTML=f'The product of {number1} and {number2} is <b>{product}</b>'

#Exponent Operation
def exponentiating_numbers(e):

    # clearing previous output  
    document.getElementById('result').innerHTML = ""

    # gets the input of user
    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    # operates
    answer = number1 ** number2

    # displays function
    display(f'The number {number1} raised to the power of {number2} is {answer}', target='result')

    document.getElementById('result').innerHTML=f'The number {number1} raised to the power of {number2} is <b>{answer}</b>'

#Float Division Operation
def dividing_float(e):

    # clearing previous output  
    document.getElementById('result').innerHTML = ""

    # gets the input of user
    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    # operates
    quotient_float = number1 / number2

    # displays function
    display(f'The number {number1} divided by {number2} is {quotient_float}', target='result')

    document.getElementById('result').innerHTML=f'The number {number1} divided by {number2} is <b>{quotient_float}</b>'

#Floor Division Operation
def dividing_floor(e):

    # clearing previous output  
    document.getElementById('result').innerHTML = ""

    # gets the input of user
    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    # operates
    quotient_floor = number1 // number2

    # displays function
    display(f'The number {number1} divided by {number2} is {quotient_floor}', target='result')

    document.getElementById('result').innerHTML=f'The number {number1} divided by {number2} is <b>{quotient_floor}</b>'

#Modulo Operation
def modulo_numbers(e):

    # clearing previous output  
    document.getElementById('result').innerHTML = ""

    # gets the input of user
    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    # operates
    remainder = number1 % number2

    # displays function
    display(f'The number {number1} modulo {number2} is {remainder}', target='result')

    document.getElementById('result').innerHTML=f'The number {number1} modulo {number2} is <b>{remainder}</b>'