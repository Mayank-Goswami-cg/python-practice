final_price = lambda price, discount: price - ((price * discount)/100)

print(final_price(int(input("Enter the price of product: ")),int(input("Enter the dicount percentage of product: "))))