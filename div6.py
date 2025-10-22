def div6(numero, k=0):
    if numero == 6*k:
        return True
    elif numero < 6*k:
        return False
    else:
        return div6(numero, k+1)