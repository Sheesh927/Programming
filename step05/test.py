def area_print(width, length):
    print(width * length)

def  area_return(width, height):
    return width * height 

room = area_return(5, 10)
area_print(5, 10)
print(f'Two rooms: {room * 2} sqaure feet')

def calculate_tip(bill, percent):
    '''Purpose: work out thr tip on a restaurant bill.
    parameters: bill (float) - the bill amount
                percent (int) - the tip percent, example 20
    Returns: the tip (float)
    '''
    return bill * (percent / 100)

print(f'Tip: ${calculate_tip(400.00, 20):.2f}')


def letter_grade(score):
    '''
    Purpose
    
    
    Returns: the letter grade (str)
    '''

    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
         return 'C'
    else:
        return 'F'

for score in [50, 73, 91, 79, 64]:
    print(f'{score}: {letter_grade(score)}')
