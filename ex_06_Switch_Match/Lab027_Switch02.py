print("Enter the which Test you want to run")
test_type  = input("Enter the Test Type : API, UI, Performance, Security\n")

match test_type:
    case "API":
        print("Running Postnam API Test")
    case "UI":
        print("Running UI Test")
    case "Performance":
        print("Running Performance Test")
    case "Security":
        print("Running Security Test")
    case _:
        print("Invalid Type")