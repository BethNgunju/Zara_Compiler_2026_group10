from symbol_table import SymbolTable

table = SymbolTable()

# Add different data types
table.add_symbol("age", "Integer", 21)
table.add_symbol("price", "Float", 150.50)
table.add_symbol("name", "String", "Zara")
table.add_symbol("marks", "Array", [70, 80, 90])
table.add_symbol("history", "Stack", [10, 20])

# Search
print("Age exists:", table.search_symbol("age"))

# Retrieve
print("Age details:", table.get_symbol("age"))

# Update
table.update_symbol("age", 22)

print("Updated age:", table.get_symbol("age"))

# Display all symbols
print("\nAll symbols:")
table.display_symbols()