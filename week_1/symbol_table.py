class SymbolTable:
    def __init__(self):
        self.symbols = {}

    # Add a new symbol
    def add_symbol(self, name, data_type, value=None):
        allowed_types = ["Integer", "Float", "String", "Array", "Stack"]

        if data_type not in allowed_types:
            print("Error: Invalid data type")
            return False

        if name in self.symbols:
            print(f"Error: {name} already exists")
            return False

        self.symbols[name] = {
            "type": data_type,
            "value": value
        }

        return True

    # Search for a symbol
    def search_symbol(self, name):
        return name in self.symbols

    # Retrieve symbol details
    def get_symbol(self, name):
        return self.symbols.get(name)

    # Update an existing symbol
    def update_symbol(self, name, new_value):
        if name not in self.symbols:
            print(f"Error: {name} does not exist")
            return False

        self.symbols[name]["value"] = new_value
        return True

    # Display all symbols
    def display_symbols(self):
        for name, details in self.symbols.items():
            print(name, details)