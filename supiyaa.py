def fibonacci_sequence(n_terms):
    term1, term2 = 0, 1
    count = 0
    sequence = []
    if n_terms <= 0:
        print("Please enter a positive integer for the number of terms.")
        return sequence
    elif n_terms == 1:
        sequence.append(term1)
        return sequence
    else:
        while count < n_terms:
            sequence.append(term1)
            nth = term1 + term2
            term1 = term2
            term2 = nth
            count += 1
        return sequence
num_terms = 25
fib_list = fibonacci_sequence(num_terms)
print(f"Fibonacci sequence with {num_terms} terms:")
for number in fib_list:
    print(number)
