from user_input_validator import UserInputValidator

validator1 = UserInputValidator()
validator2 = UserInputValidator()

values1 = ["1", "0", "-3", "10", "apple"]
values2 = ["5", "7", "banana", "-2", "3"]

#update for task 4
print("Validator 1:")
validator1.display_validation_message()
print(validator1.validate_positive_integers(values1))

print("\nValidator 2:")
validator2.display_validation_message()
print(validator2.validate_positive_integers(values2))
