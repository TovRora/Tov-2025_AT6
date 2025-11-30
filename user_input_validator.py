class UserInputValidator:
    def validate_positive_integers(self, values):
        positive_ints = []
        for v in values:
            if v.isdigit() and int(v) > 0:
                positive_ints.append(int(v))
        return positive_ints
    

    def display_validation_message(self):
        print("Validating list for positive integers...")