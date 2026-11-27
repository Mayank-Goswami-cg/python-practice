def outer():
    message = "Myself MAYANK"

    def inner():
        print(message)

    inner()

outer()