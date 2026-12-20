def print_mul_arg(*ptest):
    # *args-list
    for i in ptest:
        print(i)

print_mul_arg("QA")
print_mul_arg(2, 3, 1, 4, 3, 2, 2, 2, 2, 2, 2)
print_mul_arg("pooja", "sharma")
print_mul_arg("pooja", "sharma", "third")
print_mul_arg("pooja", "sharma", "third", 3.14)
print_mul_arg("pooja", "sharma", "third", 3.14, True)