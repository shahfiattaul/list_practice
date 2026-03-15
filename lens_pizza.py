# Created a list for toppings:
toppings = [
  "pepperoni",
  "pineapple",
  "cheese",
  "sausage",
  "olives",
  "anchovies",
  "mushrooms"
]

# Created a list for prices:
prices = [
  2,
  6,
  1,
  3,
  2,
  7,
  2
]

# Number of $2 item in the prices list:
num_two_dollar_slices = prices.count(2)

# Number of available toppings:
num_pizzas = len(toppings)

print("We sell " + str(num_pizzas) + " different kinds of pizza!")

# 2D list containing Pizza and Prices:
pizza_and_prices = [
  [2, "pepperoni"],
  [6, "pineapple"],
  [1, "cheese"],
  [3,"sausage"],
  [2,"olives"],
  [7,"anchovies"],
  [2,"mushrooms"]
]

# Sorting prices in ascending order:
pizza_and_prices.sort()

# Finding the cheapest pizza: 
cheapest_pizza = pizza_and_prices[0]

#Finding the priciest pizza:
priciest_pizza = pizza_and_prices[-1]

# Last slice sold for priciest pizza:
pizza_and_prices.pop(-1)

# Adding a new pizza Pepper
pizza_and_prices.insert(2, [2.5, "peppers"])

print(pizza_and_prices)

# sold 3 cheapest pizza
three_cheapest = pizza_and_prices[:3]

print(three_cheapest)






