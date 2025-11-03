def my_pow(b, e, m):
    
    bits = bin(e)[2:]       
    result = 1
    base = b % m
    
    print(f"Computes {b}^{e} mod {m} using  square and multiply algorithm\n")
    print(f"Exponent in binary: {bits}\n")
    
    print(f"{'step':<5}{'Bit':<5}{'action':<30}{'result (mod m)'}")
    print("-" * 60)

    step = 0
    
    for bit in bits:
        
        old_result = result
        result = (result * result) % m
        print(f"{step:<5}{bit:<5}{'Square: result = result^2 mod ':<30}{old_result}^2 = {result}")
        step += 1
        
        
        if bit == '1':
            old_result2 = result
            result = (result * base) % m
            print(f"{step:<5}{bit:<5}{'Multiply: result = result * b mod ':<30}{old_result2} * {base} = {result}")
            step += 1
    
    print("\nFinal result:", result)
    print("\n")
    return result
x=my_pow(235973,456872884723247,583884)
y=my_pow(984327455683,1253489582,994348472542)
