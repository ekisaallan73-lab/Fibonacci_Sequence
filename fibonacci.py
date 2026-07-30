def generate_fibonacci():
    sequence = [0, 1]
    while len(sequence) < 10:
        next_numbers = sequence[-1] + sequence[-2]
        sequence.append(next_numbers)
    return sequence