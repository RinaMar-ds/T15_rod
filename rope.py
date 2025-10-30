def rod_cutting(n, prices):
    tb = [0] * (n + 1)
    cuts = [0] * (n + 1)

    # go through all possible rod lengths and remember the best price
    for i in range(1, n + 1):
        max_val = 0
        
        # try all possible first cut lenghts
        for j in range(1, i + 1):
            
            # check if this current cut gives better total price
            if prices[j - 1] + tb[i - j] > max_val:
                max_val = prices[j - 1] + tb[i - j]
                cuts[i] = j
        
        # save the best price
        tb[i] = max_val
    
    # reconstruct the actual cut lengths
    result = []
    remaining = n
    while remaining > 0:
        result.append(cuts[remaining])
        remaining -= cuts[remaining] 
    
    # return the list of cut lengths
    return result

n = 10
prices = [1, 5, 8, 9, 10, 17, 17, 20, 21, 21, 24]
    
result = rod_cutting (n, prices)
print("Optimal lengths:", result)
    
total = 0
for length in result:
    total += prices[length - 1]
print("Total cost:", total)
