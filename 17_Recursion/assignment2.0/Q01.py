def sum_even_pos(n, pos=1):
  if n == 0:
    return 0
  digit = n % 10
  if pos % 2 == 0:
    return digit + sum_even_pos(n // 10, pos + 1)
  return sum_even_pos(n // 10, pos + 1)


# sum_even_pos(583246) -> 12