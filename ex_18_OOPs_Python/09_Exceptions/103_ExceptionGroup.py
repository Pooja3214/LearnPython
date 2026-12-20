eg= ExceptionGroup("Multiple_Ex", [
    ValueError("Invalid Value"),
    TypeError("Type Error "),
    ZeroDivisionError("Can't div Xero")
    ])

def chec_div(a):
    if a==0:
        raise eg