import math

# (Existing helper functions for AP, GP, Fibonacci, squares, cubes, primes, factorials, triangular, alternating, mixed, patterned differences, hybrid remain unchanged)

def is_alternating_squares_cubes(seq):
    squares = seq[::2]  # odd positions (0-based index)
    cubes = seq[1::2]   # even positions
    if all(int(math.sqrt(x))**2 == x for x in squares) and all(round(x ** (1/3))**3 == x for x in cubes):
        # Predict next term based on position
        if len(seq) % 2 == 0:  # next term should be a square
            n = int(math.sqrt(squares[-1]))
            return "Alternating Squares & Cubes", (n+1)**2
        else:  # next term should be a cube
            n = round(cubes[-1] ** (1/3))
            return "Alternating Squares & Cubes", (n+1)**3
    return None, None

def identify_sequence(seq):
    ap, d = is_arithmetic(seq)
    if ap: return f"AP → Next term: {seq[-1] + d}"

    gp, r = is_geometric(seq)
    if gp: return f"GP → Next term: {seq[-1] * r}"

    if is_fibonacci(seq): return f"Fibonacci → Next term: {seq[-1] + seq[-2]}"

    if is_square(seq):
        n = int(math.sqrt(seq[-1]))
        return f"Squares → Next term: {(n+1)**2}"

    if is_cube(seq):
        n = round(seq[-1] ** (1/3))
        return f"Cubes → Next term: {(n+1)**3}"

    if is_prime_sequence(seq): return f"Primes → Next term: {next_prime(seq[-1])}"

    if is_factorial_sequence(seq):
        return f"Factorials → Next term: {math.factorial(len(seq)+1)}"

    if is_triangular(seq):
        n = int((math.sqrt(8*seq[-1]+1)-1)/2)
        return f"Triangular → Next term: {(n+1)*(n+2)//2}"

    alt_type, next_term = is_alternating(seq)
    if alt_type: return f"{alt_type} → Next term: {next_term}"

    mixed_type, next_term = is_mixed(seq)
    if mixed_type: return f"{mixed_type} → Next term: {next_term}"

    patterned_type, next_term = is_patterned_difference(seq)
    if patterned_type: return f"{patterned_type} → Next term: {next_term}"

    hybrid_type, next_term = is_hybrid(seq)
    if hybrid_type: return f"{hybrid_type} → Next term: {next_term}"

    alt_sq_cube_type, next_term = is_alternating_squares_cubes(seq)
    if alt_sq_cube_type: return f"{alt_sq_cube_type} → Next term: {next_term}"

    return "Unknown Pattern → Needs deeper logic."

# Example aptitude-style inputs
print(identify_sequence([1,8,4,27,9,64]))   # Alternating Squares & Cubes → Next term 16
print(identify_sequence([1,1,4,8,9,27,16,64])) # Alternating Squares & Cubes → Next term 25
