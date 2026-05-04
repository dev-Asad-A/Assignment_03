
a = 2
b = 3
p = 97

G = (3, 6)  



def mod_inv(x):
    x = x % p
    if x == 0:
        return 0 
    return pow(x, p-2, p)  

def add(P, Q):
    if P is None: return Q
    if Q is None: return P

    x1, y1 = P
    x2, y2 = Q

    if P == Q:
        m = (3*x1*x1 + a) * mod_inv(2*y1) % p
    else:
        m = (y2 - y1) * mod_inv(x2 - x1) % p

    x3 = (m*m - x1 - x2) % p
    y3 = (m*(x1 - x3) - y1) % p

    return (x3, y3)


def multiply(k, P):
    result = None
    for i in range(k):
        result = add(result, P)
    return result



private_key = 5
public_key = multiply(private_key, G)

print("Private:", private_key)
print("Public :", public_key)


message = 2
M = multiply(message, G)

k = 3
C1 = multiply(k, G)
C2 = add(M, multiply(k, public_key))

print("\nEncrypted:")
print("C1:", C1)
print("C2:", C2)



def subtract(P, Q):
    x, y = Q
    return add(P, (x, (-y) % p))

S = multiply(private_key, C1)
M_dec = subtract(C2, S)

print("\nDecrypted Message Point:", M_dec)


