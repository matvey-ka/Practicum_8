counter = 0

while True:
    ticket_number = input()
    counter += 1

    if len(ticket_number) % 2 == 0:

        half = len(ticket_number) // 2
        first_half = ticket_number[:half]
        second_half = ticket_number[half:]

        sum_first_half = sum(int(digit) for digit in first_half)
        sum_second_half = sum(int(digit) for digit in second_half)

        if sum_first_half == sum_second_half:
            print(counter)
            break
