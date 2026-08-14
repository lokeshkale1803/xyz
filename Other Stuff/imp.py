numbers = [1, 2, 3, 4, 5]
 
# Without walrus operator:  calculate x * 2 twice
results = [x * 2 for x in numbers if x * 2 > 5]
 
# With walrus operator: calculate x * 2 only once
results = [y for x in numbers if (y := x * 2) > 5]