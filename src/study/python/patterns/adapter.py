class PrinterAdapter:
    def __init__(self, old_printer):
        self.old_printer = old_printer
    
    def print(self, text):
        # Adapta la interfaz antigua a la nueva interfaz
        return self.old_printer.print(text)

class OldPrinter:
    def print(self, text):
        return f"OLD: {text}"

class NewPrinter:
    def print(self, text):
        return f"NEW: {text}"

# El código cliente espera el método print()
def print_document(printer, text):
    return printer.print(text)

# Usa la impresora antigua mediante el adaptador
old_printer = OldPrinter()
adapter = PrinterAdapter(old_printer)
print(print_document(adapter, "Hello"))  # OLD: Hello