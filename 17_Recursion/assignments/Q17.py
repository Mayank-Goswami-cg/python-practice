# 17. Make progress (3 marks)
# The function below never changes n. Rewrite it so it counts down to 0 and stops.

def stop_at_zero(n):
    if n == 0:
        return

    stop_at_zero(n-1)