
#--------------------------
# class User:
#     def __init__(self, user_id, name):
#         self.user_id = user_id
#         self.name = name
#         self.books_borrowed = []
    
#     def __str__(self):
#         return f"User: {self.name} (ID: {self.user_id}) - Books borrowed: {len(self.books_borrowed)}"

# class Book:
#     def __init__(self, title, author, isbn):
#         self.title = title
#         self.author = author
#         self.isbn = isbn
#         self.available = True
#         self.borrower = None
    
#     def __str__(self):
#         status = "Available" if self.available else "Not Available"
#         return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {status}"

# class Library:
#     def __init__(self, name):
#         self.name = name
#         self.books = []
#         self.users = []
        
#     def add_book(self, book):
#         self.books.append(book)
    
#     def add_user(self, user):
#         self.users.append(user)
    
#     def borrow_book(self, book_isbn, user_id):
#         # Busca el libro y el usuario
#         book = next((book for book in self.books if book.isbn == book_isbn), None)
#         user = next((user for user in self.users if user.user_id == user_id), None)
        
#         # Comprueba si el libro y el usuario existen y si el libro está disponible
#         if not book:
#             return "Book not found"
#         if not user:
#             return "User not found"
#         if not book.available:
#             return "Book is not available"
        
#         # Actualiza el libro y el usuario
#         book.available = False
#         book.borrower = user
#         user.books_borrowed.append(book)
        
#         return "Book borrowed successfully"
    
#     def search_by_title(self, title):
#         return [book for book in self.books if title.lower() in book.title.lower()]
    
#     # TODO: Implementa el método get_statistics que devuelve un diccionario con las siguientes estadísticas:
#     # - "total_books": el número total de libros en la biblioteca
#     # - "available_books": el número de libros disponibles para préstamo
#     # - "borrowed_books": el número de libros que están prestados actualmente
#     # - "total_users": el número total de usuarios en la biblioteca
#     # - "users_with_books": el número de usuarios que han tomado prestado al menos un libro
#     def get_statistics(self):
#         # TODO: Calcula total_books como la longitud de la lista books
#         # TODO: Calcula available_books contando los libros en los que available es True
#         # TODO: Calcula borrowed_books restando available_books de total_books
#         # TODO: Calcula total_users como la longitud de la lista users
#         # TODO: Calcula users_with_books contando los usuarios cuya lista books_borrowed no esté vacía
#         # TODO: Devuelve un diccionario con todas estas estadísticas
#         total_books = len(self.books)
#         available_books = sum(1 for book in self.books if book.available)
#         borrowed_books = total_books - available_books
#         total_users = len(self.users)
#         users_with_books = sum(1 for user in self.users if user.books_borrowed)

#         return {
#             "Total Books": {total_books},
#             "Available Books": {available_books},
#             "Borrowed Books": {borrowed_books},
#             "Total Users": {total_users},
#             "Users with Books": {users_with_books}
#         }
        
#     def __str__(self):
#         return f"{self.name} Library with {len(self.books)} books and {len(self.users)} users"

# # Gestor de casos de prueba
# test_case = input()

# if test_case == "empty_library":
#     library = Library("Empty Library")
#     stats = library.get_statistics()
    
#     print(f"Total Books: {stats['total_books']}")
#     print(f"Available Books: {stats['available_books']}")
#     print(f"Borrowed Books: {stats['borrowed_books']}")
#     print(f"Total Users: {stats['total_users']}")
#     print(f"Users with Books: {stats['users_with_books']}")

# elif test_case == "with_borrowed_books":
#     library = Library("Community Library")
    
#     # Añadir libros y usuarios
#     library.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald", "123456"))
#     library.add_book(Book("To Kill a Mockingbird", "Harper Lee", "789012"))
#     library.add_book(Book("1984", "George Orwell", "345678"))
    
#     library.add_user(User("U001", "Alice"))
#     library.add_user(User("U002", "Bob"))
#     library.add_user(User("U003", "Charlie"))
    
#     # Tomar prestados algunos libros
#     library.borrow_book("123456", "U001")
#     library.borrow_book("789012", "U001") # Alice toma prestados 2 libros
#     library.borrow_book("345678", "U002") # Bob toma prestado 1 libro
    
#     stats = library.get_statistics()
#     print(f"Total Books: {stats['total_books']}")
#     print(f"Available Books: {stats['available_books']}")
#     print(f"Borrowed Books: {stats['borrowed_books']}")
#     print(f"Total Users: {stats['total_users']}")
#     print(f"Users with Books: {stats['users_with_books']}")

# elif test_case == "return_books":
#     library = Library("Return Test Library")
    
#     # Añadir libros y usuarios
#     library.add_book(Book("Python Programming", "John Smith", "111222"))
#     library.add_book(Book("Data Structures", "Jane Doe", "333444"))
    
#     library.add_user(User("U101", "David"))
#     library.add_user(User("U102", "Emma"))
    
#     # Tomar prestado un libro
#     library.borrow_book("111222", "U101")
    
#     # Obtener estadísticas antes de devolver el libro
#     stats_before = library.get_statistics()
#     print("Before returning:")
#     print(f"Total Books: {stats_before['total_books']}")
#     print(f"Available Books: {stats_before['available_books']}")
#     print(f"Borrowed Books: {stats_before['borrowed_books']}")
#     print(f"Users with Books: {stats_before['users_with_books']}")
    
#     # Implementación de la devolución del libro (estaría en la clase Library)
#     book = next((book for book in library.books if book.isbn == "111222"), None)
#     user = next((user for user in library.users if user.user_id == "U101"), None)
    
#     if book and user:
#         book.available = True
#         book.borrower = None
#         user.books_borrowed.remove(book)
#         print("Book returned successfully")
    
#     # Obtener estadísticas después de devolver el libro
#     stats_after = library.get_statistics()
#     print("\
# After returning:")
#     print(f"Total Books: {stats_after['total_books']}")
#     print(f"Available Books: {stats_after['available_books']}")
#     print(f"Borrowed Books: {stats_after['borrowed_books']}")
#     print(f"Users with Books: {stats_after['users_with_books']}")

# elif test_case == "edge_cases":
#     # Biblioteca vacía
#     empty_library = Library("Empty Library")
#     empty_stats = empty_library.get_statistics()
#     print("Empty library statistics:")
#     print(f"Total Books: {empty_stats['total_books']}")
#     print(f"Available Books: {empty_stats['available_books']}")
#     print(f"Borrowed Books: {empty_stats['borrowed_books']}")
#     print(f"Total Users: {empty_stats['total_users']}")
#     print(f"Users with Books: {empty_stats['users_with_books']}")
    
#     # Libros, pero ningún usuario
#     books_only = Library("Books Only")
#     books_only.add_book(Book("Book 1", "Author 1", "B001"))
#     books_only.add_book(Book("Book 2", "Author 2", "B002"))
#     books_stats = books_only.get_statistics()
#     print("\
# Library with books but no users:")
#     print(f"Total Books: {books_stats['total_books']}")
#     print(f"Available Books: {books_stats['available_books']}")
#     print(f"Total Users: {books_stats['total_users']}")
#     print(f"Users with Books: {books_stats['users_with_books']}")
    
#     # Usuarios, pero ningún libro
#     users_only = Library("Users Only")
#     users_only.add_user(User("U201", "User 1"))
#     users_only.add_user(User("U202", "User 2"))
#     users_stats = users_only.get_statistics()
#     print("\
# Library with users but no books:")
#     print(f"Total Books: {users_stats['total_books']}")
#     print(f"Available Books: {users_stats['available_books']}")
#     print(f"Total Users: {users_stats['total_users']}")
#     print(f"Users with Books: {users_stats['users_with_books']}")
    
#     # Casos de error
#     error_library = Library("Error Test")
#     error_library.add_book(Book("Error Book", "Error Author", "E001"))
#     error_library.add_user(User("E101", "Error User"))
    
#     print("\
# Error cases:")
#     print(f"Borrow non-existent book: {error_library.borrow_book('NONEXISTENT', 'E101')}")
#     print(f"Borrow with non-existent user: {error_library.borrow_book('E001', 'NONEXISTENT')}")

# elif test_case == "large_library":
#     large_library = Library("Large Library")
    
#     # Añade 100 libros
#     for i in range(1, 101):
#         large_library.add_book(Book(f"Book {i}", f"Author {i}", f"ISBN{i:06d}"))
    
#     # Añade 100 usuarios
#     for i in range(1, 101):
#         large_library.add_user(User(f"U{i:03d}", f"User {i}"))
    
#     # Haz que 50 usuarios pidan libros prestados
#     for i in range(1, 51):
#         large_library.borrow_book(f"ISBN{i:06d}", f"U{i:03d}")
    
#     # Haz que algunos usuarios pidan varios libros prestados
#     for i in range(1, 11):
#         large_library.borrow_book(f"ISBN{i+50:06d}", f"U{i:03d}")
    
#     stats = large_library.get_statistics()
#     print("Large library statistics:")
#     print(f"Total Books: {stats['total_books']}")
#     print(f"Available Books: {stats['available_books']}")
#     print(f"Borrowed Books: {stats['borrowed_books']}")
#     print(f"Total Users: {stats['total_users']}")
#     print(f"Users with Books: {stats['users_with_books']}")
    
#     # Verifica los cálculos
#     print("\
# Verification:")
#     print(f"Total books should be 100: {stats['total_books'] == 100}")
#     print(f"Borrowed books should be 60: {stats['borrowed_books'] == 60}")
#     print(f"Available books should be 40: {stats['available_books'] == 40}")
#     print(f"Users with books should be 50: {stats['users_with_books'] == 50}")

# elif test_case == "statistics_accuracy":
#     accuracy_library = Library("Accuracy Test")
    
#     # Añade exactamente 10 libros
#     for i in range(1, 11):
#         accuracy_library.add_book(Book(f"Book {i}", f"Author {i}", f"A{i:03d}"))
    
#     # Añade exactamente 5 usuarios
#     for i in range(1, 6):
#         accuracy_library.add_user(User(f"AU{i}", f"Accuracy User {i}"))
    
#     # Todavía no se ha prestado ningún libro
#     stats1 = accuracy_library.get_statistics()
#     print("Initial state:")
#     print(f"Total Books: {stats1['total_books']} (Expected: 10)")
#     print(f"Available Books: {stats1['available_books']} (Expected: 10)")
#     print(f"Borrowed Books: {stats1['borrowed_books']} (Expected: 0)")
#     print(f"Total Users: {stats1['total_users']} (Expected: 5)")
#     print(f"Users with Books: {stats1['users_with_books']} (Expected: 0)")
    
#     # Haz que 3 usuarios pidan libros prestados
#     accuracy_library.borrow_book("A001", "AU1")
#     accuracy_library.borrow_book("A002", "AU1")  # El usuario 1 pide 2 libros prestados
#     accuracy_library.borrow_book("A003", "AU2")  # El usuario 2 pide 1 libro prestado
#     accuracy_library.borrow_book("A004", "AU3")  # El usuario 3 toma prestado 1 libro
    
#     stats2 = accuracy_library.get_statistics()
#     print("\
# After borrowing:")
#     print(f"Total Books: {stats2['total_books']} (Expected: 10)")
#     print(f"Available Books: {stats2['available_books']} (Expected: 6)")
#     print(f"Borrowed Books: {stats2['borrowed_books']} (Expected: 4)")
#     print(f"Total Users: {stats2['total_users']} (Expected: 5)")
#     print(f"Users with Books: {stats2['users_with_books']} (Expected: 3)")

# #----------------------------------------------
# from abc import ABC, abstractmethod

# class DataProcessor(ABC):
#     """Modern interface for data processing components."""
    
#     @abstractmethod
#     def process_data(self, data):
#         """Process the provided data."""
#         pass
        
#     @abstractmethod
#     def get_results(self):
#         """Retrieve the processed results."""
#         pass


# class DataVisualizer(ABC):
#     """Modern interface for data visualization components."""
    
#     @abstractmethod
#     def visualize(self, data):
#         """Create a visualization of the data."""
#         pass
        
#     @abstractmethod
#     def export_visualization(self, filename):
#         """Export the visualization to a file."""
#         pass

# # Este archivo simula un sistema heredado con interfaces incompatibles
# # NO MODIFIQUES ESTE ARCHIVO: representa código que no puedes cambiar

# class LegacyDataAnalyzer:
#     """Legacy class for data analysis with incompatible interface."""
    
#     def __init__(self):
#         self.data = None
#         self.analysis_complete = False
#         self.results = {}
    
#     def load_data(self, data_points):
#         """Load data into the analyzer."""
#         self.data = data_points
#         print("Legacy analyzer: Data loaded successfully")
#         return True
    
#     def run_analysis(self):
#         """Run the analysis process."""
#         if not self.data:
#             print("Legacy analyzer: No data to analyze")
#             return False
            
#         # Simular el análisis
#         self.results = {
#             'mean': sum(self.data) / len(self.data),
#             'max': max(self.data),
#             'min': min(self.data)
#         }
#         self.analysis_complete = True
#         print("Legacy analyzer: Analysis complete")
#         return True
    
#     def fetch_results(self):
#         """Get the analysis results."""
#         if not self.analysis_complete:
#             print("Legacy analyzer: Analysis not yet complete")
#             return None
#         return self.results

# class LegacyChartGenerator:
#     """Legacy class for chart generation with incompatible interface."""
    
#     def __init__(self):
#         self.chart_data = None
#         self.chart_type = None
#         self.chart_created = False
    
#     def initialize_chart(self, chart_type):
#         """Set up the chart with a specific type."""
#         self.chart_type = chart_type
#         self.chart_created = False
#         print(f"Legacy chart generator: Initialized {chart_type} chart")
    
#     def add_data_series(self, data):
#         """Add data to the chart."""
#         self.chart_data = data
#         print("Legacy chart generator: Data series added")
    
#     def render(self):
#         """Generate the chart."""
#         if not self.chart_type or self.chart_data is None:
#             print("Legacy chart generator: Cannot render without chart type and data")
#             return False
            
#         self.chart_created = True
#         print(f"Legacy chart generator: {self.chart_type} chart rendered with {len(self.chart_data)} data points")
#         return True
    
#     def save_chart(self, file_path):
#         """Save the chart to a file."""
#         if not self.chart_created:
#             print("Legacy chart generator: No chart to save")
#             return False
            
#         print(f"Legacy chart generator: Chart saved to {file_path}")
#         return True

# # from interfaces import DataProcessor, DataVisualizer
# # from legacy_system import LegacyDataAnalyzer, LegacyChartGenerator

# class LegacyDataAnalyzerAdapter(DataProcessor):
#     """Adapter for LegacyDataAnalyzer to work with the DataProcessor interface."""
    
#     def __init__(self):
#         # TODO: Initialize el adaptador con una instancia de LegacyDataAnalyzer
#         # TODO: Crea self.legacy_analyzer como un objeto LegacyDataAnalyzer
#         self.legacy_analyzer = LegacyDataAnalyzer()
        
#     def process_data(self, data):
#         """Process data using the legacy analyzer."""
#         # TODO: Implementa la validación de datos para garantizar que data sea una lista
#         # TODO: Si no es una lista, lanza ValueError("Data must be a list of numeric values")
#         # TODO: Comprueba que todos los elementos de data sean numéricos (int o float)
#         # TODO: Si algún elemento no es numérico, lanza ValueError("All data items must be numeric")
#         # TODO: Usa legacy_analyzer.load_data() para cargar los datos
#         # TODO: Usa legacy_analyzer.run_analysis() para procesar los datos
#         # TODO: Devuelve True si el procesamiento se realiza correctamente
#         if not isinstance(data, list):
#             raise ValueError("Data must be a list of numeric values")

#         for item in data:
#             if not isinstance(item, (int, float)) or isinstance(item, bool):
#                 raise ValueError("All data items must be numeric")

#         self.legacy_analyzer.load_data(data)
#         self.legacy_analyzer.run_analysis()
#         return True
        
#     def get_results(self):
#         """Get results from the legacy analyzer."""
#         # TODO: Usa legacy_analyzer.fetch_results() para obtener los resultados
#         # TODO: Devuelve un diccionario vacío {} si results es None
#         # TODO: De lo contrario, devuelve los resultados tal como se recibieron
#         results = self.legacy_analyzer.fetch_results()
#         if results is None:
#             return {}
#         return results

# class LegacyChartGeneratorAdapter(DataVisualizer):
#     """Adapter for LegacyChartGenerator to work with the DataVisualizer interface."""
    
#     def __init__(self, chart_type="bar"):
#         # TODO: Crea self.legacy_chart_generator como una instancia de LegacyChartGenerator
#         # TODO: Guarda chart_type como self.chart_type
#         # TODO: Llama a legacy_chart_generator.initialize_chart() con chart_type
#         self.legacy_chart_generator = LegacyChartGenerator()
#         self.chart_type = chart_type
#         self.legacy_chart_generator.initialize_chart(chart_type)
        
#     def visualize(self, data):
#         """Create visualization using the legacy chart generator."""
#         # TODO: Implementa la validación de datos para garantizar que data sea una lista
#         # TODO: Si no es una lista, lanza ValueError("Data must be a list of numeric values")
#         # TODO: Comprueba que todos los elementos de data sean numéricos (int o float)
#         # TODO: Si algún elemento no es numérico, lanza ValueError("All data items must be numeric")
#         # TODO: Usa legacy_chart_generator.add_data_series() para agregar datos
#         # TODO: Usa legacy_chart_generator.render() para crear el gráfico
#         # TODO: Devuelve el estado de éxito de render()
#         if not isinstance(data, list):
#             raise ValueError("Data must be a list of numeric values")

#         for item in data:
#             if not isinstance(item, (int, float)) or isinstance(item, bool):
#                 raise ValueError("All data items must be numeric")

#         self.legacy_chart_generator.add_data_series(data)
#         return self.legacy_chart_generator.render()

        
#     def export_visualization(self, filename):
#         """Export the visualization to a file using the legacy chart generator."""
#         # TODO: Comprueba si filename termina en '.png', '.jpg' o '.pdf'
#         # TODO: Si no hay una extensión válida, añade '.png' de forma predeterminada
#         # TODO: Usa legacy_chart_generator.save_chart() para guardar el archivo
#         # TODO: Devuelve el estado de éxito de save_chart()
#         if not filename.lower().endswith((".png", ".jpg", ".pdf")):
#             filename += ".png"
#         return self.legacy_chart_generator.save_chart(filename)

# class AnalyticsSystem:
#     """Modern analytics system that works with the new interfaces."""
    
#     def __init__(self, data_processor: DataProcessor, data_visualizer: DataVisualizer):
#         """Initialize with processor and visualizer components."""
#         # TODO: Guarda data_processor como self.processor
#         # TODO: Guarda data_visualizer como self.visualizer
#         self.processor = data_processor
#         self.visualizer = data_visualizer
        
#     def analyze_and_visualize(self, data, output_file="output.png"):
#         """Process data and create visualization."""
#         # TODO: Usa self.processor.process_data() para procesar los datos de entrada
#         # TODO: Usa self.processor.get_results() para obtener los resultados del análisis
#         # TODO: Usa self.visualizer.visualize() para crear una visualización de los datos
#         # TODO: Usa self.visualizer.export_visualization() para guardar en output_file
#         # TODO: Devuelve un diccionario con las claves "analysis_results" y "visualization_file"
#         # TODO: "analysis_results" debe contener los resultados de processor
#         # TODO: "visualization_file" debe contener el parámetro output_file
#         self.processor.process_data(data)
#         results = self.processor.get_results()
        
#         self.visualizer.visualize(data)
#         self.visualizer.export_visualization(output_file)
        
#         return {
#             "analysis_results": results,
#             "visualization_file": output_file
#         }
        
#     def get_analysis_summary(self):
#         """Get a summary of the analysis results."""
#         # TODO: Obtén los resultados usando self.processor.get_results()
#         # TODO: Si results está vacío o es None, devuelve "No analysis results available"
#         # TODO: Crea una lista de resumen recorriendo los elementos de results
#         # TODO: Para los valores numéricos (int, float), usa el formato "{key}: {value:.2f}"
#         # TODO: Para los demás valores, usa el formato "{key}: {value}"
#         # TODO: Une todos los elementos del resumen con caracteres de nueva línea y devuelve el resultado
#         results = self.processor.get_results()
        
#         if not results:
#             return "No analysis results available"
        
#         summary = []
#         for key, value in results.items():
#             if isinstance(value, (int, float)) and not isinstance(value, bool):
#                 summary.append(f"{key}: {value:.2f}")
#             else:
#                 summary.append(f"{key}: {value}")
                
#         return "\n".join(summary)

# # Importar todas las clases necesarias
# # from adapters import LegacyDataAnalyzerAdapter, LegacyChartGeneratorAdapter
# # from modern_system import AnalyticsSystem

# # Gestor integral de casos de prueba
# test_case = input()

# if test_case == "basic_adapter_test":
#     # Probar la funcionalidad básica del adaptador
#     processor = LegacyDataAnalyzerAdapter()
#     data = [1, 2, 3, 4, 5]
#     processor.process_data(data)
#     results = processor.get_results()
#     print(f"Results: {results}")

# elif test_case == "visualizer_adapter_test":
#     # Probar el adaptador del visualizador
#     visualizer = LegacyChartGeneratorAdapter("bar")
#     data = [10, 20, 30, 40, 50]
#     success = visualizer.visualize(data)
#     if success:
#         export_success = visualizer.export_visualization("test_chart.png")
#         print(f"Visualization exported: {export_success}")

# elif test_case == "analytics_system_test":
#     # Probar el sistema de análisis completo
#     processor = LegacyDataAnalyzerAdapter()
#     visualizer = LegacyChartGeneratorAdapter("line")
#     system = AnalyticsSystem(processor, visualizer)
    
#     data = [15, 25, 35, 45, 55]
#     result = system.analyze_and_visualize(data, "analytics_output.png")
#     print(f"System result: {result}")

# elif test_case == "validation_error_test":
#     # Probar los errores de validación
#     processor = LegacyDataAnalyzerAdapter()
#     try:
#         processor.process_data("invalid_data")
#         print("Validation failed - should have raised ValueError")
#     except ValueError as e:
#         print(f"Validation error caught: {e}")

# elif test_case == "empty_data_test":
#     # Probar con datos vacíos
#     processor = LegacyDataAnalyzerAdapter()
#     try:
#         processor.process_data([])
#         results = processor.get_results()
#         print(f"Empty data results: {results}")
#     except Exception as e:
#         print(f"Empty data error: {e}")

# elif test_case == "chart_types_test":
#     # Probar diferentes tipos de gráficos
#     chart_types = ["bar", "line", "pie"]
#     data = [5, 15, 25, 35]
    
#     for chart_type in chart_types:
#         visualizer = LegacyChartGeneratorAdapter(chart_type)
#         success = visualizer.visualize(data)
#         print(f"{chart_type} chart created: {success}")

# elif test_case == "file_extension_test":
#     # Probar el manejo de extensiones de archivo
#     visualizer = LegacyChartGeneratorAdapter()
#     data = [1, 2, 3, 4]
#     visualizer.visualize(data)
    
#     # Probar varios formatos de nombres de archivo
#     filenames = ["test", "test.jpg", "test.pdf", "test.png"]
#     for filename in filenames:
#         success = visualizer.export_visualization(filename)
#         print(f"Export '{filename}': {success}")

# elif test_case == "summary_test":
#     # Probar el resumen del análisis
#     processor = LegacyDataAnalyzerAdapter()
#     visualizer = LegacyChartGeneratorAdapter()
#     system = AnalyticsSystem(processor, visualizer)
    
#     data = [10, 20, 30, 40, 50, 60]
#     system.analyze_and_visualize(data)
#     summary = system.get_analysis_summary()
#     print("Analysis Summary:")
#     print(summary)

# elif test_case == "mixed_data_test":
#     # Probar con datos numéricos mixtos
#     processor = LegacyDataAnalyzerAdapter()
#     data = [1.5, 2, 3.7, 4, 5.2]
#     processor.process_data(data)
#     results = processor.get_results()
#     print(f"Mixed data results: {results}")

# elif test_case == "invalid_numeric_test":
#     # Prueba con datos numéricos no válidos
#     processor = LegacyDataAnalyzerAdapter()
#     try:
#         processor.process_data([1, 2, "three", 4, 5])
#         print("Validation failed - should have raised ValueError")
#     except ValueError as e:
#         print(f"Invalid numeric data error: {e}")

# elif test_case == "no_results_summary_test":
#     # Prueba el resumen sin resultados
#     processor = LegacyDataAnalyzerAdapter()
#     visualizer = LegacyChartGeneratorAdapter()
#     system = AnalyticsSystem(processor, visualizer)
    
#     summary = system.get_analysis_summary()
#     print(f"No results summary: {summary}")

# elif test_case == "large_dataset_test":
#     # Prueba con un conjunto de datos más grande
#     processor = LegacyDataAnalyzerAdapter()
#     data = list(range(1, 101))  # 1 a 100
#     processor.process_data(data)
#     results = processor.get_results()
#     print(f"Large dataset - Mean: {results.get('mean', 'N/A'):.2f}")
#     print(f"Large dataset - Min: {results.get('min', 'N/A')}")
#     print(f"Large dataset - Max: {results.get('max', 'N/A')}")

# elif test_case == "complete_workflow_test":
#     # Prueba el flujo de trabajo completo con múltiples operaciones
#     processor = LegacyDataAnalyzerAdapter()
#     bar_visualizer = LegacyChartGeneratorAdapter("bar")
#     line_visualizer = LegacyChartGeneratorAdapter("line")
    
#     data = [12, 18, 25, 32, 28, 35, 42]
    
#     # Crea sistemas de análisis con distintos visualizadores
#     bar_system = AnalyticsSystem(processor, bar_visualizer)
#     line_system = AnalyticsSystem(LegacyDataAnalyzerAdapter(), line_visualizer)
    
#     # Ejecuta los análisis
#     bar_result = bar_system.analyze_and_visualize(data, "bar_chart.png")
#     line_result = line_system.analyze_and_visualize(data, "line_chart.png")
    
#     print("Complete workflow test completed")
#     print(f"Bar chart result: {bar_result['visualization_file']}")
#     print(f"Line chart result: {line_result['visualization_file']}")
    
#     # Obtén los resúmenes
#     print("Bar system summary:")
#     print(bar_system.get_analysis_summary())
#     print("Line system summary:")
#     print(line_system.get_analysis_summary())

#----------------------------------------
# class Subject:
#     def __init__(self):
#         self._observers = []
    
#     def attach(self, observer):
#         self._observers.append(observer)
        
#     def detach(self, observer):
#         self._observers.remove(observer)
        
#     def notify(self, data):
#         for observer in self._observers:
#             observer.update(data)
            
# class Observer:
#     def update(self, data):
#         pass

# # Escribe aquí tu clase WeatherStation
# class WeatherStation(Subject):
#     def __init__(self):
#         super().__init__()
#         self._temperature = 0

#     def set_temperature(self, temperature):
#         self._temperature = temperature
#         return self.notify(self._temperature)

#     def get_temperature(self):
#         return self._temperature

# # Escribe aquí tu clase WeatherDisplay

# class WeatherDisplay(Observer):
#     def __init__(self, name):
#         self.name = name

#     def update(self, temperature):
#         return f"Display {self.name}: Current temperature is {temperature}C"

# # Create weather station and displays
# station = WeatherStation()
# phone_display = WeatherDisplay("Phone")
# tablet_display = WeatherDisplay("Tablet")

# # Attach displays to station
# station.attach(phone_display)
# station.attach(tablet_display)

# # Update temperature - both displays will be notified
# station.set_temperature(25.5)

#----------------------------
# class Logger:
#     def log(self, level, *messages, **options):
#         timestamp = options.get('timestamp', False)
#         color = options.get('color', 'default')
        
#         if timestamp:
#             print("[2024-01-01 12:00:00]", end=" ")
#         print(f"[{level}]", end=" ")
#         for message in messages:
#             print(message, end=" ")

# logger = Logger()
# logger.log("INFO", "User", "logged", "in", timestamp=True, color="green")

# class Person:
#     def __init__(self, name, **kwargs):
#         self.name = name
#         self.details = kwargs
    
#     def show_info(self):
#         print(f"Name: {self.name}")
#         for key, value in self.details.items():
#             print(f"{key}: {value}")

# person = Person("Alice", age=25, city="New York", job="Engineer")
# person.show_info()

#------------------------
# class Logger:
#     def log_message(self, level, *messages):
#         print(f"[{level}]", end=" ")
#         for message in messages:
#             print(message, end=" ")
#         print()

# logger = Logger()
# logger.log_message("INFO", "User", "logged", "in")

# class Calculator:
#     def add_numbers(self, *args):
#         return sum(args)

# calc = Calculator()
# result1 = calc.add_numbers(1, 2, 3)  # 6
# result2 = calc.add_numbers(10, 20, 30, 40, 50)  # 150
# result3 = calc.add_numbers()
# print(result3)

#-------------------------
# class MyContext:
#     def __enter__(self):
#         print("Entering the context")
#         return self
    
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         print("Exiting the context")
#         return False  # No suprimas las excepciones

# with MyContext() as ctx:
#     print("Inside the context")

#--------------------------
# def loud_greet(cls):
#     original_greet = cls.greet  # Guarda el método original

#     def new_greet(self):
#         result = original_greet(self)  # Llama al original
#         return result.upper()          # Mejora el resultado

#     cls.greet = new_greet  # Reemplaza con la versión envuelta
#     return cls

# @loud_greet
# class EnhancedPerson:
#     def __init__(self, name):
#         self.name = name

#     def greet(self):
#         return f"Hello, my name is {self.name}"

# person = EnhancedPerson("Alice")
# print(person.greet())  # HELLO, MY NAME IS ALICE


# def add_farewell(cls):
#     def farewell(self):
#         return f"Goodbye from {self.name}"
    
#     cls.farewell = farewell  # Añade el método a la clase
#     return cls

# @add_farewell
# class EnhancedPerson:
#     def __init__(self, name):
#         self.name = name
        
#     def greet(self):
#         return f"Hello, my name is {self.name}"

# person = EnhancedPerson("Alice")
# print(person.greet())     # Hola, me llamo Alice
# print(person.farewell())  # Adiós de parte de Alice

#----------------------
# class Engine:
#     def start(self):
#         return "Engine started"

# class Car:  # Car "has an" Engine
#     def __init__(self):
#         self.engine = Engine()  # Composición
    
#     def start(self):
#         return self.engine.start()

# car = Car()
# print(car.start())  # Utiliza el motor integrado

#-------------------
# class CustomList:
#     def __init__(self, items):
#         self.items = items
    
#     def __len__(self):
#         return len(self.items)
    
#     def __getitem__(self, index):
#         return self.items[index]
    
#     def __setitem__(self, index, value):
#         self.items[index] = value
    
#     def __iter__(self):
#         return iter(self.items)
    
#     def __contains__(self, item):
#         return item in self.items

# my_list = CustomList([1, 2, 3, 4])
# print(len(my_list))  # 4

# print(my_list[2])    # 3
# print(my_list[0])    # 1

# print(3 in my_list)     # True
# print(100 in my_list)   # False

# for item in my_list:
#     print(item)

#-----------------------------
# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __add__(self, other):
#         return Vector(self.x + other.x, self.y + other.y)
    
#     def __mul__(self, scalar):
#         return Vector(self.x * scalar, self.y * scalar)
    
#     def __str__(self):
#         return f"Vector({self.x}, {self.y})"

# v1 = Vector(2, 3)
# v2 = Vector(5, 7)
# result = v1 + v2  # Llama a v1.__add__(v2)
# print(result)

# scaled = v1 * 3   # Llama a v1.__mul__(3)
# print(scaled)

#-------------------------------------
# class Counter:
#     def __init__(self, initial_value=0):
#         # TODO: Inicializa el contador con el parámetro initial_value
#         # TODO: Guarda initial_value como un atributo de instancia llamado 'count'
#         self.count = initial_value
    
#     def __str__(self):
#         # TODO: Devuelve una representación del contador como cadena de texto
#         # TODO: El formato debe ser exactamente "Count: {self.count}"
#         return f"Count: {self.count}"
    
#     def __add__(self, other):
#         # TODO: Implementa la suma entre un Counter y un número
#         # TODO: Devuelve una nueva instancia de Counter con count = self.count + other
#         # TODO: Esto permite expresiones como: counter + 5
#         return Counter(self.count + other)

# # Gestor completo de casos de prueba
# test_case = input()

# if test_case == "init_test":
#     # TODO: Prueba la inicialización con el valor predeterminado
#     # Crea un contador sin argumentos e imprímelo
#     # Salida esperada: "Count: 0"
#     counter_case = Counter()
#     print(counter_case)

# elif test_case == "init_with_value":
#     # TODO: Prueba la inicialización con un valor específico
#     # Crea un contador con el valor inicial 10 e imprímelo
#     # Nota: print() llama implícitamente a __str__, pero aquí nos centramos en probar __init__
#     # Salida esperada: "Count: 10"
#     counter_case = Counter(10)
#     print(counter_case)


# elif test_case == "addition":
#     # TODO: Prueba la operación de suma
#     # Crea un contador con el valor 3, súmale 7 e imprime el resultado
#     # Salida esperada: "Count: 10"
#     counter_case = Counter(3)
#     result = counter_case + 7
#     print(str(result))


# elif test_case == "chained_addition":
#     # TODO: Prueba las operaciones de suma encadenadas
#     # Crea un contador con valor 1, súmale 2, luego suma 3 al resultado e imprímelo
#     # Salida esperada: "Count: 6"
#     counter_case = Counter(1)
#     result = counter_case + 2 + 3
#     print(result)

# elif test_case == "negative_values":
#     # TODO: Prueba con valores negativos
#     # Crea un contador con valor -5 e imprímelo
#     # Luego súmale -3 e imprime el resultado
#     # Salidas esperadas: "Count: -5" y "Count: -8"
#     counter_case = Counter(-5)
#     print(counter_case)
#     result = counter_case + (-3)
#     print(result)

# elif test_case == "zero_value":
#     # TODO: Prueba con valores cero
#     # Crea un contador con valor 0, súmale 0 e imprímelo
#     # Salida esperada: "Count: 0"
#     counter_case = Counter(0)
#     result = counter_case + 0
#     print(result)

# elif test_case == "large_values":
#     # TODO: Prueba con valores grandes
#     # Crea un contador con valor 1000000 y súmale 9000000
#     # Salida esperada: "Count: 10000000"
#     counter_case = Counter(1000000)
#     result = counter_case + 9000000
#     print(result)

# elif test_case == "multiple_counters":
#     # TODO: Prueba la interacción entre varios contadores
#     # Crea counter1 con valor 5 y counter2 con valor 10
#     # Imprime ambos contadores
#     # Salidas esperadas: "Count: 5" y "Count: 10"
#     counter1 = Counter(5)
#     counter2 = Counter(10)
#     print(counter1)
#     print(counter2)

# elif test_case == "type_validation":
#     # TODO: Prueba la suma de diferentes tipos
#     # Intenta sumar un float (2.5) a un contador con valor 5
#     # Salida esperada: "Count: 7.5"
#     counter_case = Counter(5)
#     result = counter_case + 2.5
#     print(result)
    
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
    
#     def __str__(self):
#         return f"{self.title} by {self.author}"
    
#     def __len__(self):
#         return self.pages

# my_book = Book("Python Programming", "John Smith", 350)
# print(len(my_book))   # Llama a __len__ automáticamente

# print(my_book)        # Llama a __str__ automáticamente
# print(str(my_book))   # También llama a __str__

#------------------------------
# class Persona:
#     def __init__(self, nombre):
#         self._nombre = nombre

#     @property
#     def nombre(self):
#         return self._nombre

#     @nombre.deleter
#     def nombre(self):
#         print("Eliminando nombre...")
#         del self._nombre

# p = Persona("Ana")
# del p.nombre  # Activa el método decorado con @nombre.deleter

# class Player:
#     def __init__(self, name):
#         self.name = name
#         self._score = 0
#         self._level = 1
    
#     @property
#     def score(self):
#         return self._score
    
#     @score.setter
#     def score(self, value):
#         if value >= 0:
#             self._score = value
#             self._level = (value // 1000) + 1
#         else:
#             raise ValueError("Score cannot be negative")
    
#     @score.deleter
#     def score(self):
#         print(f"Resetting {self.name}'s progress")
#         self._score = 0
#         self._level = 1
    
#     @property
#     def level(self):
#         return self._level

# player = Player("Alice")
# player.score = 2500
# print(f"Score: {player.score}, Level: {player.level}")  # Score: 2500, Level: 3

# del player.score
# print(f"Score: {player.score}, Level: {player.level}")  # Score: 0, Level: 1

#---------------------------
# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         # TODO: Define un método abstracto para calcular el área
#         # Este método será implementado por las clases hijas
#         pass
    
#     @abstractmethod
#     def perimeter(self):
#         # TODO: Define un método abstracto para calcular el perímetro
#         # Este método será implementado por las clases hijas
#         pass
    
#     def describe(self):
#         # TODO: Implementa un método concreto que devuelva una descripción
#         # La descripción debe ser exactamente: "This is a shape with area [area] and perimeter [perimeter]"
#         # Usa self.area() y self.perimeter() para obtener los valores
#         return "This is a shape with area {self.area()} and perimeter {self.perimeter()}"

# # TODO: Importa el módulo math para pi
# import math

# class Circle(Shape):
#     def __init__(self, radius):
#         # TODO: Inicializa Circle con el radio dado
#         # Guarda el radio como atributo de instancia
#         self.radius = radius
    
#     def area(self):
#         # TODO: Implementa el método area para un círculo
#         # Fórmula: π * radius²
#         # Usa math.pi para el valor de π
#         return math.pi * self.radius **2
    
#     def perimeter(self):
#         # TODO: Implementa el método perimeter para un círculo
#         # Fórmula: 2 * π * radius
#         # Usa math.pi para el valor de π
#         return 2 * math.pi * self.radius
    
#     def __str__(self):
#         # TODO: Sobrescribe el método __str__ para devolver una descripción
#         # La descripción debe ser exactamente: "Circle with radius [radius]"
#         return f"Circle with radius {self.radius}"

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         # TODO: Inicializa Rectangle con los valores dados de width y height
#         # Guarda width y height como atributos de instancia
#         self.width = width
#         self.height = height
    
#     def area(self):
#         # TODO: Implementa el método area para un rectángulo
#         # Fórmula: width * height
#         return self.width * self.height
    
#     def perimeter(self):
#         # TODO: Implementa el método perimeter para un rectángulo
#         # Fórmula: 2 * (width + height)
#         return 2 * (self.width + self.height)
    
#     def __str__(self):
#         # TODO: Sobrescribe el método __str__ para devolver una descripción
#         # La descripción debe ser exactamente: "Rectangle with width [width] and height [height]"
#         return f"Rectangle with width {self.width} and height {self.height}"


#----------------------
# from abc import ABC, abstractmethod

# class Drawable(ABC):
#     @abstractmethod
#     def draw(self):
#         pass
#     @abstractmethod
#     def resize(self, width, height):
#         pass

# class Circle(Drawable):
#     def __init__(self, radius):
#         self.radius = radius
#     def draw(self):
#         return "Drawing a circle"
#     def resize(self, width, height):
#         self.radius = min(width, height) / 2
#         return f"Resized circle to radius {self.radius}"

# class Rectangle(Drawable):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     def draw(self):
#         return "Drawing a rectangle"
#     def resize(self, width, height):
#         self.width = width
#         self.height = height
#         return f"Resized rectangle to {width}x{height}"

# shapes = [Circle(5), Rectangle(3, 4)]
# for shape in shapes:
#     print(shape.draw())
#     print(shape.resize(10, 8))

#----------------------
# class Duck:
#     def swim(self):
#         return "Duck swimming"
    
#     def quack(self):
#         return "Quack!"

# class Person:
#     def swim(self):
#         return "Person swimming"
    
#     def quack(self):
#         return "Person imitating a duck: Quack!"

# def make_it_swim_and_quack(duck_like_object):
#     print(duck_like_object.swim())
#     print(duck_like_object.quack())

# make_it_swim_and_quack(Duck())
# make_it_swim_and_quack(Person())

#------------------
# class Device:
#     # TODO: Implementa el método power_on
#     # TODO: Este método debe devolver la cadena "Device powered on"
#     def power_on(self):
#         return "Device powered on"

# class Screen(Device):
#     # TODO: Sobrescribe el método power_on de la clase Device
#     # TODO: Este método debe devolver la cadena "Screen powered on"
#     def power_on(self):
#             return "Screen powered on"

# class Computer(Device):
#     # TODO: Sobrescribe el método power_on de la clase Device
#     # TODO: Este método debe devolver la cadena "Computer powered on"
#     def power_on(self):
#         return "Computer powered on"

# class Laptop(Screen, Computer):
#     # TODO: Observa que Laptop hereda tanto de Screen como de Computer
#     # TODO: El orden de herencia es importante (primero Screen, luego Computer)
#     # TODO: No es necesario sobrescribir power_on(): se usará el MRO para determinar qué método llamar
#     pass

# def explain_mro(class_name):
#     # TODO: Imprime el MRO (orden de resolución de métodos) de la clase indicada
#     # TODO: Formato: "MRO for [class name]:" (nota: SIN espacio después de los dos puntos)
#     # TODO: Usa class_name.__name__ para obtener el nombre de la clase
#     # TODO: Usa class_name.__mro__ para obtener la tupla del MRO
#     # TODO: Imprime el nombre de cada clase del MRO en una línea distinta
#     # TODO: Crea una instancia de la clase
#     # TODO: Llama a power_on() en la instancia y guarda el resultado
#     # TODO: Imprime: "Power on result: [result]"
#     # TODO: Imprime una línea en blanco para mejorar la legibilidad
#     print(f"MRO for {class_name.__name__}:")
    
#     for cls in class_name.__mro__:
#         print(cls.__name__)
        
#     instance = class_name()
#     result = instance.power_on()
    
#     print(f"Power on result: {result}")
#     print()

# # Prueba tu código
# # TODO: Llama a explain_mro() con cada clase: Device, Screen, Computer y Laptop
# explain_mro(Device)
# explain_mro(Screen)
# explain_mro(Computer)
# explain_mro(Laptop)

#--------------------------------
# class Device:
#     def __init__(self, brand):
#         # TODO: Guarda el parámetro brand como atributo de instancia (self.brand)
#         self.brand = brand
    
#     def power_on(self):
#         # TODO: Devuelve la cadena "Device powered on"
#         print("Device powered on")

# class Internet:
#     def connect(self):
#         # TODO: Devuelve la cadena "Connected to the internet"
#         print("Connected to the internet")

# class Smartphone(Device, Internet):
#     def __init__(self, brand, model):
#         # TODO: Llama al constructor de la clase padre (Device) con el parámetro brand usando super()
#         # TODO: Guarda el parámetro model como atributo de instancia (self.model)
#         super().__init__(brand)
#         self.model = model
    
#     def make_call(self, number: int):
#         # TODO: Devuelve una cadena con formato "Calling {number}" donde {number} es el valor del parámetro
#         print(f"Calling {number}")

# my_phone = Smartphone("Apple", "iPhone 13")

# # TODO: Llama al método power_on() del smartphone e imprime su resultado
# my_phone.power_on()
# # TODO: Llama al método connect() del smartphone e imprime su resultado
# my_phone.connect()
# # TODO: Llama al método make_call() del smartphone con el parámetro "123-456-7890" e imprime su resultado
# my_phone.make_call("123-456-7890")

#---------------------------
# class Animal:
#     def __init__(self, name):
#         self.name = name
    
#     def eat(self):
#         return f"{self.name} is eating"

# class Flyable:
#     def fly(self):
#         return f"{self.name} is flying"

# class Bird(Animal, Flyable):
#     def __init__(self, name, species):
#         super().__init__(name)  # Llama al método __init__ de Animal
#         self.species = species
    
#     def sing(self):
#         return f"{self.name} is singing"

# sparrow = Bird("Sparrow", "House sparrow")
# print(Bird.__mro__)  # Orden de resolución de métodos

#-----------------------------
# class Animal:
#     def __init__(self, name):
#         self.name = name
#         print(f"Animal created: {name}")
# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name)  # Llama al __init__ de la clase padre
#         self.breed = breed
#         print(f"Dog breed set: {breed}")

# buddy = Dog("Buddy", "Golden Retriever")
# print(f"Name: {buddy.name}, Breed: {buddy.breed}")

#----------------------
# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance  # Privado: no se puede modificar directamente
    
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             return True
#         return False
    
#     def get_balance(self):
#         return self.__balance

# # Sin atributos privados:
# # account.__balance = -1000000  # ¡Desastre! Se permite un saldo negativo

# # Con atributos privados:
# account = BankAccount(100)
# account.deposit(50)           # Seguro: validado
# print(account.get_balance())  # 150

# class Person:
#     def __init__(self, name, age):
#         self.__name = name   # "private" - se le aplica la modificación de nombres
#         self.__age = age     # "private" - se le aplica la modificación de nombres
    
#     def get_name(self):
#         return self.__name
    
#     def set_age(self, age):
#         if age >= 0:
#             self.__age = age
#         else:
#             print("Age must be positive!")

# person = Person("Charlie", 35)
# # Esto no funciona:
# # print(person.__name)  # AttributeError

# # Pero esto funciona (no recomendado):
# print(person._Person__name)  # Charlie

#----------------------
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
    
#     @property
#     def area(self):
#         return self.width * self.height

# rect = Rectangle(5, 3)
# print(rect.area)  # Calcula 5 * 3 = 15

# class Person:
#     def __init__(self, name, age):
#         self._name = name
#         self._age = age
    
#     @property
#     def age(self):
#         return self._age
    
#     @age.setter
#     def age(self, value):
#         if value < 0:
#             raise ValueError("Age cannot be negative")
#         self._age = value

# person = Person("Alice", 30)
# person.age = 31     # Usa el setter con validación
# print(person.age)   # Usa el getter

# # Esto provocaría un error:
# person.age = -5   # ValueError: La edad no puede ser negativa

#--------------------
# class MathHelper:
#     @staticmethod
#     def add(a, b):
#         return a + b
    
#     @staticmethod
#     def is_even(number):
#         return number % 2 == 0

#---------------------------------
# from collections.abc import Callable
# # without the import only use func, it means def my_decorator(func)
# def my_decorator(func: Callable) -> Callable:
#   def wrapper():
#     print("Before function runs")
#     func()
#     print("After function runs")

#   return wrapper

# @my_decorator
# def say_hello():
#     print("Hello!")

# say_hello()

#----------------------------
# class Book:
#     def __init__(self, title, author, pages=0):
#         # Escribe tu código aquí: asigna valores a self.title, self.author y self.pages
#         self.title = title
#         self.author = author
#         self.pages = pages

# n = int(input())
# books = []
# for _ in range(n):
#     title, author, pages = input().split("|")
#     # Escribe tu código aquí: crea un Book, pasando pages solo si se proporcionó, y luego agrégalo a books
#     if pages == "":
#         book = Book(title, author)
#         books.append(book)
#     else:
#         book = Book(title, author, int(pages))
#         books.append(book)

# total = 0
# for b in books:
#     if b.pages == 0:
#         print(f"'{b.title}' by {b.author}, page count unknown")
#     else:
#         print(f"'{b.title}' by {b.author}, {b.pages} pages")
#         total += b.pages

# print(f"Total known pages: {total}")

#-------------------------------
# class ShoppingCart:
#     def add_item(self, price):
#         # Tu código aquí: suma price a self.total y devuelve el nuevo valor de self.total
#         self.total += price
#         return self.total

#     def apply_discount(self, percent):
#         # Tu código aquí: resta percent% de self.total a self.total,
#         # imprime "Applied {percent}% discount: -{discount}" y luego devuelve self.total
#         discount = self.total * (percent / 100)
#         self.total -= discount
#         print(f"Applied {percent}% discount: -{int(discount)}")
#         return self.total


#     def get_total(self):
#         # Tu código aquí: devuelve self.total
#         return int(self.total)

#     def checkout(self):
#         # Tu código aquí: imprime "Thank you for shopping!"
#         print("Thank you for shopping!")

# cart = ShoppingCart()
# cart.total = 0
# highest = 0

# n = int(input())
# for _ in range(n):
#     parts = input().split()
#     if parts[0] == "ADD":
#         new_total = cart.add_item(int(parts[1]))
#         if new_total > highest:
#             highest = new_total
#     else:
#         cart.apply_discount(int(parts[1]))

# cart.checkout()
# print(f"Total: ${cart.get_total()}")
# print(f"Highest total reached: ${highest}")

#--------------------------------
# class Account:
#     def deposit(self, amount):
#         # Tu código aquí: suma amount a self.balance
#         self.balance += amount
#         return self.balance

#     def describe(self):
#         # Tu código aquí: imprime f"{self.owner} has balance {self.balance}"
#         print(f"{self.owner} has balance {self.balance}")

# n = int(input())
# accounts = []
# for _ in range(n):
#     owner, balance = input().split()
#     a = Account()
#     a.owner = owner
#     a.balance = int(balance)
#     accounts.append(a)

# m = int(input())
# for _ in range(m):
#     idx, amount = input().split()
#     accounts[int(idx) - 1].deposit(int(amount))

# for a in accounts:
#     a.describe()

#--------------------------
# class Student:
#     school = "Python High School"

# n = int(input())
# students = []
# for _ in range(n):
#     name, grade = input().split()
#     # Tu código aquí: crea un objeto Student, asígnale un nombre y una nota, y añádelo a students
#     student = Student()
#     student.name = name
#     student.grade = grade 
#     students.append(student)

# k = int(input())
# new_school = input()
# # Tu código aquí: asigna a students[k - 1] su propio atributo school con el valor new_school
# students[k - 1].school = new_school

# for s in students:
#     # Tu código aquí: imprime f"{s.name} has grade {s.grade} at {s.school}"
#     print(f"{s.name} has grade {s.grade} at {s.school}")

#------------------------
# def factorial(n):
#     # Escribe el código aquí
#     count = 1
#     if n>=0:
#         for i in range(1, n+1):
#             count *= i
#     return count

# print(factorial(5))
# print(factorial(2))

# def sumOfDigits(n: int):
#     # Escribe el código aquí
#     count = 0
#     for number in str(n):
#         count += int(number)
#     return count

# # print(sumOfDigits(482))

# def countVowels(s: str):
#     # Escribe el código aquí
#     vocals = ['a', 'e', 'i', 'o', 'u']
#     count = 0
#     for letter in s:
#         if letter.lower() in vocals:
#             count += 1
#     return count

# # print(countVowels("Interview"))

# def reverseString(s: str) -> str:
#     # Escribe el código aquí
#     return s[::-1]

#----------------------------------
# def transform_dataset(data: list[dict]):

#     qualified_students = {}
#     subject_summary = {}

#     for student in data:

#         student_id = student["student_id"]
#         grades = student["grades"]
#         subjects = student["subjects"]

#         if grades and all(grade > 70 for grade in grades):

#             average = round(sum(grades) / len(grades), 2)

#             qualified_students[student_id] = average

#             for subject in set(subjects):
#                 if subject in subject_summary:
#                     subject_summary[subject] += 1
#                 else:
#                     subject_summary[subject] = 1

#     return {
#         "qualified_students": qualified_students,
#         "subject_summary": subject_summary
#     }

# print(transform_dataset([
#     {
#         "student_id": "S123", 
#         "grades": [88, 92, 85], 
#         "subjects": ["Math", "Science", "History"]
#     },
#     {
#         "student_id": "S124", 
#         "grades": [65, 95, 80], 
#         "subjects": ["Math", "Science", "English"]
#     },
#     {
#         "student_id": "S125", 
#         "grades": [91, 89, 92], 
#         "subjects": ["Math", "Physics", "History"]
#     }
# ]))

#---------------------------

# def analyze_text(text):
#     # Tu solución aquí
    
#     # 1. Divide el texto en palabras y normalízalas
#     # (conviértelo a minúsculas y elimina la puntuación)
#     def division_words(words: str):
#         signs = '.,!?:;"()'
#         return [word.strip(signs) for word in words.lower().split()]
    
#     # 2. Cuenta las ocurrencias de cada palabra
#     division_text = division_words(text)

#     def words_count(phrases: list[str]):
#         word_count = {}
#         for phrase in phrases:
#             for word in phrase.lower().split():
#                 word_count[word] = word_count.get(word, 0) + 1
        
#         return word_count
    
#     # 3. Encuentra el número de palabras únicas
#     print(division_text)
#     count = words_count(division_text)
#     print(count)
#     unique_count: list[str] = [word for word, quantity in count.items() if quantity == 1]
#     # 4. Identifica las palabras repetidas (que aparecen más de una vez)
#     repeated_words = sorted([word for word, quantity in count.items() if quantity > 1])
#     # 5. Encuentra las palabras palíndromas
#     palindromes = sorted([word for word, quantity in count.items() if word == word[::-1]])
#     # 6. Devuelve los resultados en un diccionario con listas ordenadas
#     return {
#     'unique_count': len(count),
#     'repeated_words': repeated_words,
#     'palindromes': palindromes
# }

# print(analyze_text("Wow! Did Hannah see that Race car? Mom was there too. Hannah did see it!"))

#--------------------------------------
# datos = [
#     {"name": "Ana", "email":"ana@gmail.com", "phone":"1234567"},
#     {"name": "Luis", "email":"luis@gmail.com", "phone":"1234567"},
#     {"name": "Alis", "email":"alis@gmail.com", "phone":"12334567"},
#     {"name": "Sara", "email":"alis@gmail.com", "phone":"1233456734"},
# ]

# def organize_contacts(contact_list):

#     # 1. Funciones auxiliares
#     def is_valid_email(email):
#         return '@' in email and '.' in email and ' ' not in email

#     def clean_phone(phone):
#         return ''.join(ch for ch in phone if ch.isdigit())

#     # 2. Crear conjuntos para detectar duplicados
#     seen_emails = set()
#     seen_phones = set()
#     clean_contacts = []

#     # 3. Procesar cada contacto
#     for contact in contact_list:

#         # Estandarizar email y teléfono
#         email = contact["email"].lower()
#         phone = clean_phone(contact["phone"])

#         # Validar email y teléfono
#         if not is_valid_email(email) or len(phone) != 10:
#             continue

#         # Comprobar duplicados
#         if email in seen_emails or phone in seen_phones:
#             continue

#         # Registrar email y teléfono
#         seen_emails.add(email)
#         seen_phones.add(phone)

#         # Agregar contacto limpio
#         clean_contacts.append({
#             "name": contact["name"],
#             "email": email,
#             "phone": phone
#         })

#     # 4. Devolver lista limpia
#     return clean_contacts

# print(organize_contacts(datos))

#---------------------------------
# def clean_email_list(emails: list) -> list:
#     cleaned_emails = map(lambda email: email.strip().lower(), emails)

#     valid_emails = filter(
#         lambda email: (
#             email.count('@') == 1 and
#             len(email.split('@')[0]) > 0 and
#             len(email.split('@')[1]) > 0
#         ),
#         cleaned_emails
#     )

#     return list(valid_emails)

# emails = [
#     " Ann@X.com ",
#     "juan@gmail.com",
#     "@hotmail.com",
#     "maria@",
#     "test@@gmail.com",
#     " PEDRO@OUTLOOK.COM "
# ]

# # print(clean_email_list(emails))
# numbers = [-4, 0, 5, 2, 8, -3, 7]
# filtred_numbers = filter(lambda x: x>0, numbers)
# procesed_numers = map(lambda x: x*2 if x%2==0 else x*3, filtred_numbers)
# print(list(procesed_numers))

#------------------------
# def get_prime_numbers(numbers: list[int]):
#     # Define una función auxiliar para comprobar si un número es primo
#     # Un número n es primo si n >= 2 y no tiene divisores entre 2 e int(n**0.5) + 1
#     def is_prime(n: int)-> bool:
#         #TODO: Retorna False si n es menor que 2
#         #TODO: Itera desde 2 hasta int(n**0.5) + 1 y retorna False si algún divisor divide a n de forma exacta
#         #TODO: Retorna True si no se encontraron divisores
#         if n<2:
#             return False
#         for i in range(2, int(n**0.5)+1):
#             if n % i == 0:
#                 return False

#         return True
    
#     # Usa filter() con la función auxiliar para seleccionar los números primos
#     prime_numbers = filter(is_prime, numbers)
    
#     # Retorna la lista de los números primos seleccionados
#     return list(prime_numbers)

# print(get_prime_numbers([2,3,4,5,10,11,13,17,18,19]))
#---------------------
# inventory: dict = {}

# def add_item(item: str, price:float, stock: int):
#     if item in inventory:
#         return f"Error: Item '{item}' already exists."
#     else:
#         inventory[item] = {'price': price, 'stock': stock}
#         return f"Item '{item}' added successfully."

# def update_stock(item: str, quantity: int):
#     if item not in inventory:
#         return f"Error: Item '{item}' not found."
#     else:
#         inventory[item]['stock'] += quantity
#         new_stock = inventory[item]['stock']
#         if new_stock<0:
#             inventory[item]['stock'] -= quantity
#             return f"Error: Insufficient stock for '{item}'."
#         else:
#             return f"Stock for '{item}' updated successfully."

# def check_availability(item: str):
#     if item not in inventory:
#         return f"Item not found"
#     else:
#         return inventory[item]['stock']

# def sales_report(sales: dict[str, int]):
#     total = 0.0

#     for item, quantity in sales.items():
#         if item not in inventory:
#             print(f"Error: Item '{item}' not found.")
#             continue
#         if inventory[item]['stock'] < quantity:
#             print(f"Error: Insufficient stock for '{item}'.")
#             continue
        
#         inventory[item]['stock'] -= quantity
#         total += inventory[item]['price']*quantity
#     return f"Total revenue: ${total:.2f}"

# # Prueba
# add_item("Apple", 0.5, 50)
# add_item("Banana", 0.2, 60)

# sales = {"Apple": 30, "Banana": 20, "Orange": 10}  # Orange should print an error

# print(sales_report(sales))  # Should output: Total revenue: $19.00
# print(inventory)

#-----------------------------------
# def handle_shopping_cart(orders):
#     cart = {}

#     for order in orders:
#         try:
#             if ":" not in order:
#                 print(f"Invalid format: {order}")
#                 continue

#             item, quantity = order.split(":")

#             quantity = int(quantity)

#             if quantity < 0:
#                 print(f"Negative quantity not allowed: {order}")
#                 continue

#             if item in cart:
#                 cart[item] += quantity
#             else:
#                 cart[item] = quantity

#         except ValueError:
#             print(f"Invalid quantity: {order}")

#         except Exception as e:
#             print(f"Unexpected error: {e}")

#     return cart
#-------------------------------
# def process_data(input_string):
#     try:
#         # Intenta convertir la cadena de entrada a un entero
#         number = int(input_string)
#         # Calcula 100 dividido por el valor de entrada
#         division = 100/number 
#         # Devuelve el resultado
#         return division
#     except ValueError:
#         # Maneja el caso en el que la entrada no se puede convertir a un entero
#         print("Input must be a number!")
#     except ZeroDivisionError:
#         # Maneja el caso en el que la entrada es cero
#         print("Cannot divide by zero!")
#     except:
#         # Maneja cualquier otra excepción inesperada
#         print("An unexpected error occurred!")
#     return None

# number_int = input()
# print(process_data(number_int))

# try:
#     number = int(input())
#     print(f"You entered: {number}")
# except ValueError:
#     print("Invalid input! Please enter a valid number.")

#----------------------------
# def sum_nested(nested_list):
#     total = 0
#     for element in nested_list:
#         if isinstance(element, list):  # Comprobar si el elemento es una lista
#             # TODO: Llamar recursivamente a sum_nested en la sublista y añadir al total
#             total += sum_nested(element)
#         else:
#             # TODO: Añadir el entero directamente al total
#             total += element
#     return total

# print(sum_nested([1, [2, 3], [4, [5, 6]], 7]))

# def sum_digits(n: int) -> int:
#     n = abs(n)
#     if n == 0:
#         return 0
#     return (n % 10) + sum_digits(n // 10)

# print(sum_digits(738))  # 18

# def fibonacci(n):
#     # Escribe el código aquí
#     if n<0:
#         return
#     elif n==0 or n==1:
#         return 0
#     elif n==2:
#         return 1
#     return fibonacci(n-1) + fibonacci(n-2)

# print(fibonacci(9))

# def recursive_reverse(s):
#     if len(s) <= 1:  # Caso base: cadena vacía o de un solo carácter
#         return s
#     else:
#         return recursive_reverse(s[1:]) + s[0]  # Paso recursivo

# text = "hello"
# result = recursive_reverse(text)
# print(result)
# # Salida: olleh

# def factorial(n):
#     if n == 1:  # Caso base
#         return 1
#     return n * factorial(n - 1)  # Llamada recursiva

# print(factorial(5))  # Salida: 120

# def print_sequence(n):
#     # Escribe el código aquí
#     if n<0:
#         return
#     elif n==0:
#         print('Blast off')
#     else:
#         print(f"T-minus + {n}")
#     print_sequence(n-1)

# print(print_sequence(5))

# def count_down(n):
#     # Escribe el código aquí
#     if n<0:
#         return
#     print(n)
#     count_down(n-1)
    
# print(count_down(3))

# def sum_to_n(n):
#     if n == 0:  # Caso base
#         return 0
#     return n + sum_to_n(n - 1)  # Paso recursivo

# print(sum_to_n(5))  # Salida: 15

#---------------------------------
# def sort_tuples(data):
#     # Escribe el código aquí
#     new_data = sorted(data, key = lambda x:x[1])
#     return new_data

# print(sort_tuples([("Alice", 25), ("Bob", 30), ("Charlie", 20)]))
# # vals = [-3, 1, -2, 4]
# # print(sorted(vals, key=lambda x: abs(x)))

# words = ["cat", "elephant", "dog", "bear"]
# result = sorted(words, key=lambda x: len(x))
# print(result[0])

# names = ["Alice", "Bob", "Charlie", "Diana"]
# sorted_names = sorted(names, key=lambda x: len(x))
# print(sorted_names)
# # Salida: ['Bob', 'Alice', 'Diana', 'Charlie']

# grades = {"Alice": 85, "Bob": 90, "Charlie": 78}
# sorted_grades = sorted(grades.items(), key=lambda x: x[1])
# print(sorted_grades)
# # Salida: [('Charlie', 78), ('Alice', 85), ('Bob', 90)]

# numbers = [-10, 15, -20, 25]
# sorted_numbers = sorted(numbers, key=lambda x: abs(x))
# print(sorted_numbers)
# # Salida: [-10, 15, -20, 25]

# data = [("Alice", 25), ("Bob", 30), ("Charlie", 25)]
# sorted_data = sorted(data, key=lambda x: (x[1], x[0]))
# print(sorted_data)
# # Salida: [('Alice', 25), ('Charlie', 25), ('Bob', 30)]

# # Lee un número de la entrada
# number = int(input())

# # Define tu función lambda aquí
# categorize_number = lambda categorize: "Positive" if number>0 else "Zero" if number==0 else "Negative" 

# # Llama a tu función lambda con el número de entrada e imprime el resultado
# print(categorize_number(number))

# grade_status = lambda score: "Amazing!" if score == 100 else "Pass" if score >= 60 else "Fail"
# print(grade_status(100))  # Salida: "Pass"

# # Formato: lambda parámetros: valor_si_verdadero if condición else valor_si_falso
# is_adult = lambda age: "Adult" if age >= 18 else "Minor"

# print(is_adult(20))  # Salida: "Adult"
# print(is_adult(15))  # Salida: "Minor"

# add = lambda x, y: x + y
# result = add(5, 3)
# print(result)
# print(add(1,2))
# # Salida: 8

#-----------------------------------
# def elements_of_freedom(elements):
#     # Tu solución aquí
    
#     # Paso 1: Filtrar elementos con longitud >= 5
#     elements_with_lenght_minor_5 = [element for element in elements if len(element)>=5]
#     # Paso 2: Convertir los elementos filtrados a mayúsculas
#     elements_uppercase = [element.upper() for element in elements_with_lenght_minor_5]
#     # Paso 3: Crear una lista de elementos únicos
#     unique_elements = sorted(list(set(elements_uppercase)))
    
#     # Paso 4: Devolver el resultado final
#     return unique_elements
#     #HAY QUE CORREGIRLO
# print(elements_of_freedom(["apple", "banana", "cherry", "date", "apple", "banana", "grape", "fig"]))

#-------------------------------
# def house_of_lists(list_of_lists):
#     # Escribe el código aquí
#     list_minor_50 = [list_minor for list_minor in list_of_lists if sum(list_minor)<=50]
#     new_list_minor_5 = [num for inner in list_minor_50 for num in inner]
#     new_list = [number for number in new_list_minor_5 if number<5]
#     return new_list

# print(house_of_lists([[10, 20, 30], [1, 2, 3], [5, 50, 5], [0, 3, 6, 9]]))

# outer = [[1, 2], [3, 4], [5, 6]]
# flat = [num for inner in outer for num in inner]
# print(flat)
# # Output: [1, 2, 3, 4, 5, 6]

# def sum_positive_evens(numbers):
#     # Escribe el código aquí
#     return sum([number for number in numbers if number%2==0 and number>0])

# print(sum_positive_evens([-10, -5, 0, 2, 4, 7, 10, 12]))

# numbers = [1, 2, 3, 4, 5]
# sum_of_squares = sum([n * n for n in numbers])
# print(sum_of_squares)
# # Salida: 55

# numbers = [-3, -1, 0, 1, 3]
# min_absolute = min([abs(n) for n in numbers])
# print(min_absolute)
# # Salida: 0

# numbers = [1, 2, 3, 4, 5, 6]
# max_even = max([n for n in numbers if n % 2 == 0])
# print(max_even)
# # Salida: 6

#-----------------------
# def get_word_lengths(words):
#     # Escribe el código aquí
#     lengt_word = [len(word) for word in words]
#     return (lengt_word)

# print(get_word_lengths(["python", "list", "comprehension", "challenge"]))

#--------------------------

# def analyze_grades(grades):
#     # Escribe el código aquí
#     if not grades:
#         return None
#     ratings = grades.values()
#     average = sum(ratings)/len(ratings)
#     lowest = min(ratings)
#     top_student = max(grades, key=grades.get)
#     highest = grades[top_student]
#     bottom_student = min(grades, key=grades.get)
    
#     return {
#         "average": average,
#         "highest": highest,
#         "lowest": lowest,
#         "top_student": top_student,
#         "bottom_student": bottom_student
#     }


# # Prueba la función
# student_grades = {'Alice': 85, 'Bob': 92, 'Charlie': 78, 'David': 95, 'Eve': 88}
# result = analyze_grades(student_grades)
# print(result)

#---------------------------------
# student_records = {}

# def add_student(name: str, age: int, courses: list[str]):
#     if name in student_records:
#         print(f"Student '{name}' already exists.")
#     else:
#         student_records[f"{name}"] = {"age": age, "grades": set(), "courses": set(courses)}
#         print(f"Student '{name}' added successfully.")

# def add_grade(name: str, grade: int):
#     if name not in student_records:
#         print(f"Student '{name}' not found.")
#     else:
#         student_records[f"{name}"]["grades"].add(grade)
#         print(f"Grade {grade} added for student '{name}'.")

# def is_enrolled(name: str, course: str):
#     if name not in student_records:
#         print(f"Student '{name}' not found.")
#         return False
#     else:
#         if course in student_records[f"{name}"]["courses"]:
#             return True
#         else:
#             return False

# def calculate_average_grade(name: str):
#     if name not in student_records:
#         print(f"Student '{name}' not found.")
#         return None
#     else:
#         lenght_grades = len(list(student_records[f"{name}"]["grades"]))
#         if lenght_grades == 0:
#             return 0
#         else:
#             count = 0
#             for grade in student_records[f"{name}"]["grades"]:
#                 count += grade
#             return count/lenght_grades

# def list_students_by_course(course: str):
#     students = []

#     for name, data in student_records.items():
#         if course in data["courses"]:
#             students.append(name)

#     return students

# def filter_top_students(threshold: float):
#     top_students = []

#     for name in student_records:
#         average = calculate_average_grade(name)
#         if average > threshold:
#             top_students.append(name)

#     return top_students
    
# add_student("Alice", 20, ["Math", "Physics"])
# add_student("Bob", 22, ["Math", "Biology"])
# add_student("Diana", 23, ["Chemistry", "Physics"])
# add_grade("Alice", 90)
# add_grade("Alice", 85)
# add_grade("Bob", 75)
# add_grade("Diana", 95)
# print(filter_top_students(80))  # Debería devolver ["Alice", "Diana"]
# print(filter_top_students(90))  # Debería devolver ["Diana"]
# print(filter_top_students(100))  # Debería devolver una lista vacía

#-----------------------------------------------------
# student_records = {}

# def add_student(name: str, age: int, courses: list[str]):
#     if name in student_records:
#         print(f"Student '{name}' already exists.")
#     else:
#         student_records[f"{name}"] = {"age": age, "grades": set(), "courses": set(courses)}
#         print(f"Student '{name}' added successfully.")

# def add_grade(name: str, grade: int):
#     if name not in student_records:
#         print(f"Student '{name}' not found.")
#     else:
#         student_records[f"{name}"]["grades"].add(grade)
#         print(f"Grade {grade} added for student '{name}'.")

# add_student("Alice", 20, ["Math", "Physics"])
# add_student("Bob", 22, ["Biology", "Chemistry"])
# add_grade("Alice", 90)
# add_grade("Alice", 85)
# add_grade("Bob", 75)
# add_grade("Charlie", 80)  # Non-existent student
# print(student_records)

# # Leer la entrada para los tres partidos
# match1 = eval(input())
# match2 = eval(input())
# match3 = eval(input())

# # 1. Encontrar jugadores que participaron en los tres partidos
# players_in_all_matches = match1 & match2 & match3

# # 2. Encontrar jugadores que participaron en exactamente dos partidos
# players_in_two_matches = ((match1 & match2) | (match1 & match3) | (match2 & match3)) - players_in_all_matches

# # 3. Encontrar jugadores que participaron en un solo partido
# players_in_one_match = (match1 ^ match2 ^ match3) - players_in_all_matches

# # 4. Contar el total de jugadores únicos
# total_unique_players = len(match1 | match2 | match3)

# # 5. Encontrar jugadores solo en el Partido 1
# players_in_match1_only = match1 - (match2 | match3)

# # Imprimir los resultados en el formato especificado
# print(f"Players in all matches: {sorted(list(players_in_all_matches))}")
# print(f"Players in exactly two matches: {sorted(list(players_in_two_matches))}")
# print(f"Players in only one match: {sorted(list(players_in_one_match))}")
# print(f"Total unique players: {total_unique_players}")
# print(f"Players in Match 1 only: {sorted(list(players_in_match1_only))}")

#--------------

# def check_sets(set1, set2):
#     # Comprueba si set1 es un subconjunto de set2
#     is_subset = set1 <= set2

#     # Comprueba si set2 es un superconjunto de set1
#     is_superset = set2 >= set1

#     # Comprueba si set1 es un subconjunto propio de set2
#     is_proper_subset = set1 < set2

#     # Comprueba si set2 es un superconjunto propio de set1
#     is_proper_superset = set2 > set1

#     # Devuelve un diccionario que contiene los resultados
#     return {
#         "is_subset": is_subset,
#         "is_superset": is_superset,
#         "is_proper_subset": is_proper_subset,
#         "is_proper_superset": is_proper_superset
#     }

# print(check_sets({1,2}, {1,2,3,4}))

# region1 = eval(input())
# region2 = eval(input())
# region3 = eval(input())

# shared_treasures = region1 & region2 & region3
# unique_treasures_region1 = region1 - region2 -region3
# all_treasures = region1 | region2 | region3
# exclusive_treasures = (
#     (region1 - region2 - region3)
#     .union(region2 - region1 - region3)
#     .union(region3 - region1 - region2)
# )

# print("Shared treasures:", sorted(list(shared_treasures)))
# print("Unique treasures in region1:", sorted(list(unique_treasures_region1)))
# print("All treasures:", sorted(list(all_treasures)))
# print("Exclusive treasures:", sorted(list(exclusive_treasures)))

# numbers = {10, 20, 30, 40 ,50}
# numbers.discard(35)
# popped_element = numbers.pop()
# print(popped_element)
# numbers.clear()
# print(numbers)

# def manage_list(list1, element_to_append, index_to_remove):
#     # Escribe el código aquí
#     list1.append(element_to_append)
#     lenght = len(list1)
#     if index_to_remove < lenght:
#         list1.pop(index_to_remove)
#     new_lenght = len(list1)
#     if new_lenght > 3:
#         return "The list has more than 3 elements"
#     else:
#         return "The list has 3 or fewer elements"

# print(manage_list([1,2,3],4,0))

# def compare_strings(str1: str, str2: str):
#     # Escribe el código aquí
#     dictionary = {}
#     dictionary['is_substring'] = str1 in str2
#     dictionary['starts_with'] = str2.startswith(str1)
#     dictionary['ends_with'] = str2.endswith(str1)
#     dictionary['is_equal'] = str1.lower() == str2.lower()
#     return dictionary

# print(compare_strings('hello', 'HELLO'))

# def check_inventory(products, quantities):
#     if 'Apples' in products:
#         print("Apples are in stock.")

#     if 'Oranges' not in products:
#         print("Oranges are not in stock.")

#     if 'Bananas' in quantities:
#         print("Bananas quantity is tracked.")

#     if 'Grapes' not in quantities:
#         print("Grapes quantity is not tracked.")

# products = ["Cherries", "Oranges", "Watermelons", "Apples"]
# quantities = {"Pears": 15, "Cherries": 40, "Apples": 25}

# check_inventory(products, quantities)

# num = 7
# result = "even" if num % 2 == 0 else "odd"
# print(result)
#------------------------------------
# def display_menu():
#     menu = [
#         "1. Add Contact",
#         "2. View Contact",
#         "3. Edit Contact",
#         "4. Delete Contact",
#         "5. List All Contacts",
#         "6. Exit"
#     ]
#     print("Contact Book Menu:")
#     for item in menu:
#         print(item)


# def add_contact(contact_book):
#     name = input()
#     phone = input()
#     email = input()
#     address = input()

#     if name in contact_book:
#         print("Contact already exists!")
#     else:
#         contact_book[name] = {
#             "phone": phone,
#             "email": email,
#             "address": address
#         }

#         print("Contact added successfully!")

# def view_contact(contact_book):
#     name = input()

#     if name in contact_book:
#         print(f"Name: {name}")
#         print(f"Phone: {contact_book[name]['phone']}")
#         print(f"Email: {contact_book[name]['email']}")
#         print(f"Address: {contact_book[name]['address']}")
#     else:
#         print("Contact not found!")

# def edit_contact(contact_book):
#     name = input()

#     if name in contact_book:
#         phone = input()
#         email = input()
#         address = input()

#         if phone != "":
#             contact_book[name]["phone"] = phone

#         if email != "":
#             contact_book[name]["email"] = email

#         if address != "":
#             contact_book[name]["address"] = address

#         print("Contact updated successfully!")
#     else:
#         print("Contact not found!")

# def delete_contact(contact_book):
#     name = input()

#     if name in contact_book:
#         contact_book.pop(f'{name}')
#         print("Contact deleted successfully!")
#     else:
#         print("Contact not found!")

# def list_all_contacts(contact_book):
#     if not contact_book:
#         print("No contacts available.")
#     else:
#         for name, details in contact_book.items():
#             print(f"Name: {name}")
#             print(f"Phone: {details['phone']}")
#             print(f"Email: {details['email']}")
#             print(f"Address: {details['address']}")
#             print()

# contact_book = {}

# while True:
#     display_menu()

#     choice = input()

#     if choice == "1":
#         add_contact(contact_book)

#     elif choice == "2":
#         view_contact(contact_book)

#     elif choice == "3":
#         edit_contact(contact_book)

#     elif choice == "4":
#         delete_contact(contact_book)

#     elif choice == "5":
#         list_all_contacts(contact_book)

#     elif choice == "6":
#         break

#     else:
#         print("Invalid choice. Please try again.")
    
#------------------------------------
# def frequency_counter(data_list):
#     frequency = {}

#     for item in data_list:
#         if item in frequency:
#             frequency[item] += 1
#         else:
#             frequency[item] = 1

#     return frequency

# numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

# result = frequency_counter(numbers)

# print(result)

# def print_product_details(product_data):
#     # Escribe el código aquí
#     if product_data == {}:
#         print('No product information available')
#     else:
#         for key, value in product_data.items():
#             print(f"{key.capitalize()}: {value}")

# print(print_product_details({"name":"Laptop","brand":"Dell","price":799.99,"stock":15}))

# d = {'x': 10}
# for k, v in d.items():
#     print(v)

# def check_inventory(inventory, item):
#     # Escribe el código aquí
#     value = inventory[f"{item}"]
#     if item in inventory:
#         value = inventory[f"{item}"]
#         return f"{item} is in stock. Quantity: {value}"
#     else:
#         return f"{item} is not in stock"

# print(check_inventory({"apple":10,"banana":5,"orange":7}, 'banana'))

# my_dict = {}
# age = my_dict.get('age')
# print(age)

# recipe_book = {
#     "Pancakes": ["flour", "milk", "eggs", "sugar"],
#     "Salad": ["lettuce", "tomato", "cucumber", "olive oil"]
# }

# print(recipe_book["Pancakes"])

# recipe_book["Smoothie"] = ["banana", "milk", "honey"]

# recipe_book["Smoothie"].append("blueberries")

# print(recipe_book)

# def update_inventory(inventory_dict, item, quantity):
#     # Escribe el código aquí
#     if item in inventory_dict:
#         inventory_dict[item] += quantity
#     else:
#         inventory_dict[item] = quantity
#     return inventory_dict

# def update_employee_info(employee_dict, key, value):
#     # Escribe el código aquí
#     employee_dict[key] = value
#     return employee_dict

# info = {"city": "Paris"}
# info["city"] = "London"
# info["country"] = "UK"
# print(len(info))

# scores = {"math": 95, "science": 88}
# print(scores["history"])
# print(list((10,20,30)))
# print(list("python"))
# print(list(range(1,6)))

# def calculate_discount(price, discount_percentage):
#     # Escribe el código aquí
#     amount = price*(discount_percentage/100)
#     final_price = price - amount

#     return round(final_price, 2)

# print(calculate_discount(75.5, 10))

# print(round(4.5))
# print(round(7.892, 1))
# print(round(456.78, -1))

# for _ in range(3):
#     print(_)

# prices = input().split(",")
# for i in range(len(prices)):
#     prices[i] = int(prices[i])

# items = input().split(",")
# budget_per_item = int(input())

# affordable_items = []
# cant_afford = 0
# total_needed = 0

# for i in range(len(prices)):
#     if prices[i] <= budget_per_item:
#         affordable_items.append(items[i])
#         total_needed += prices[i]
#     else:
#         cant_afford += 1

# print("Can buy:", affordable_items)
# print("Total budget needed:", total_needed)
# print("Can't afford:", cant_afford)
#----------------------------
# def find_occurrences(text: str, pattern: str):
#     count = 0
#     positions = []

#     if pattern == "":
#         return (False, 0, [])

#     start = 0

#     while True:
#         index = text.find(pattern, start)

#         if index == -1:
#             break

#         count += 1
#         positions.append(index)

#         start = index + 1

#     return (count > 0, count, positions)

# try:
#     text = input()
#     pattern = input()
# except EOFError:
#     pass
# else:
#     result = find_occurrences(text, pattern)
#     print(result)

#-------------------------

# n = int(input())
# for i in range(1, n+1 ,2):
#     print(i*"*")

# print("Welcome to the Daily Expense Tracker!")
# print()
# print("Menu: ")
# menu = ["Add a new expense", "View all expenses", "Calculate total and average expense", "Clear all expenses", "Exit"]
# for index, element in enumerate(menu, start=1):
#     print(f"{index}. {element}")

# expenses = []
# while True:
#     option = int(input())
#     if option == 1:
#         value = float(input())
#         expenses += [value]
#         print("Expense added successfully!")
#     elif option == 2:
#         lenght_expenses = len(expenses)
#         if lenght_expenses == 0:
#             print("No expenses recorded yet.")
#         else:
#             print("Your expenses: ")
#             for index, item in enumerate(expenses, start=1):
#                 print(f"{index}. {item}")
#     elif option == 3:
#         total = 0
#         for item in expenses:
#                 total += item
#         lenght_expenses = len(expenses)
#         if lenght_expenses == 0:
#             print("No expenses recorded yet.")
#         else:
#             print(f"Total expense: {total}")
#             average = total/lenght_expenses
#             print(f"Average expense: {average}")
#     elif option == 4:
#         expenses.clear()
#         expenses == []
#         print("All expenses cleared.")
#     elif option == 5:
#         print("Exiting the Daily Expense Tracker. Goodbye!")
#         break
#     else:
#         print("Invalid choice. Please try again.")

# print("Welcome to the Daily Expense Tracker!")
# print()
# print("Menu: ")
# menu = ["Add a new expense", "View all expenses", "Calculate total and average expense", "Clear all expenses", "Exit"]
# for index, element in enumerate(menu, start=1):
#     print(f"{index}. {element}")

# expenses = []
# while True:
#     option = int(input())
#     if option == 1:
#         value = float(input())
#         expenses += [value]
#         print("Expense added successfully!")
#     elif option == 2:
#         lenght_expenses = len(expenses)
#         if lenght_expenses == 0:
#             print("No expenses recorded yet.")
#         else:
#             print("Your expenses: ")
#             for index, item in enumerate(expenses, start=1):
#                 print(f"{index}. {item}")
#     elif option == 3:
#         total = 0
#         for item in expenses:
#                 total += item
#         lenght_expenses = len(expenses)
#         average = total/lenght_expenses
#         if lenght_expenses == 0:
#             print("No expenses recorded yet.")
#         else:
#             print(f"Total expense: {total}")
#             print(f"Average expense: {average}")
#     elif option == 5:
#         print("Exiting the Daily Expense Tracker. Goodbye!")
#         break

# def not_mutual_friends(list1, list2):
#     # Escribe tu código debajo
#     lst3 = []
#     for element in list1:
#         if element not in list2:
#             lst3 += [element]
#     for element in list2:
#         if element not in list1:
#             lst3 += [element]
    
#     return lst3

# print(not_mutual_friends(["John", "Emma", "Mike", "Sarah"], ["Emma", "Tom", "Sarah", "Peter"]))

# # Divide cada cadena de entrada en una lista, usando comas como separadores
# lst1 = input().split(",")
# lst2 = input().split(",")
# # Escribe tu código a continuación
# lst3 = []
# for element in lst1:
#     if element not in lst2:
#         lst3 += [element]

# print(lst3)

# numbers = input().split()
# # Escribe tu código debajo
# new_numbers = [numbers[0]] + numbers + numbers[::-1] + [numbers[-1]]
# new_numbers = new_numbers*2
# print(new_numbers)

# #Sliging
# original_list = input().split(',')
# # Escribe tu código debajo
# list1 = original_list[2::4]
# list2 = original_list[2:-2:1]
# list3 = original_list[-1::-2]
# list4 = original_list[:3] + original_list[-3:]


# # No cambies nada debajo de esta línea
# print("List 1:", list1)
# print("List 2:", list2)
# print("List 3:", list3)
# print("List 4:", list4)

# lst = input().split(",")
# # Escribe tu código a continuación
# middle = len(lst)//2
# print(lst[1::3])
# print(lst[5::-1])
# print(lst[middle::2])

# input_list = input().split(', ')
# # Escribe tu código a continuación
# lenght = len(input_list)
# new_input_list = []
# if lenght >= 5:
#     new_input_list = input_list[:2] + input_list[-2:]
# else:
#     new_input_list.append(input_list[0])
#     new_input_list.append(input_list[-1])

# print(new_input_list)

# lst = input().split(",")
# # Escribe tu código a continuación
# new_lst = []
# length = len(lst)
# middle = length//2
# if len(lst) % 2 == 0:
#     new_lst = lst[middle-1:middle+1]
# elif len(lst) %2 != 0:
#     new_lst = lst[middle-1: middle+2]
#     new_lst.sort()
# else:
#     new_lst.append(lst[middle]) 

# print(new_lst)

# numbers = input()
# prefix = input()

# list_numbers = numbers.split()
# new_numbers = " ".join([prefix + num for num in list_numbers])
# print(new_numbers)

# text = input()
# delimiter = input()
# # Escribe tu código debajo
# list_text = text.split()
# new_text = delimiter.join(list_text)
# print(new_text)

# text = input()
# # Escribe tu código debajo
# count = 0
# for char in text:
#     char_lower = char.lower()
#     if char_lower == "s":
#         count += 1

# print(count)

# text = input()
# # Escribe tu código a continuación
# # Pista: Para ignorar las diferencias entre mayúsculas y minúsculas, puedes convertir los caracteres a minúsculas con el método .lower().
# # Ejemplo: char.lower()
# count = 0
# for char in text:
#     char_lower = char.lower()
#     if char_lower == "p":
#         count += 1
# print(count)

# lst = input().split()
# # Escribe tu código debajo
# new_lst = []
# for index, word in enumerate(lst):
#     numword = len(word)
#     if numword>3 or word.startswith("a"):
#         new_lst.append(index)
# print(new_lst)

# lst = list(map(int, input().split(",")))
# # Escribe tu código debajo
# new_lst = []
# for index, num in enumerate(lst):
#     if num % 5 == 0 or num < 50:
#         new_lst.append(index)
    
# print(new_lst)

# numbers = input().split(',')
# sum = 0
# for number in numbers:
#     if int(number) % 2 == 0:
#         sum += int(number)

# print(sum)

# def reverse(lst):
#     # Escribe el código aquí
#     lst_reverse = []
#     for i in range(len(lst)):
#         lst_reverse.append(lst[len(lst)-i-1])
#     return lst_reverse

# print(reverse([1,2,3]))

# def combine_and_filter(lst, threshold):
#     # Escribe el código aquí
#     lst_correct = []
#     for element in lst:
#         if element > threshold:
#             lst_correct.append(element)
#     lst_correct.sort()
#     return lst_correct

# print(combine_and_filter([1, 5, 3, 2, 7, 4], 3))

# def merge(lst1, lst2):
#     # Escribe el código aquí
#     lstmerge = []
#     for element1 in lst1:
#         lstmerge.append(element1)
#     for element2 in lst2:
#         lstmerge.append(element2)
#     lstmerge.sort()
#     return lstmerge

# print(merge([1], [2]))

# lst = [1,2,3,4]

# def sum_elements(lst):
#     # Escribe el código aquí
#     sum = 0
#     for i in range(len(lst)):
#         sum += lst[i]
#     print(sum)

# sum_elements(lst)

# def values(lst):
#     # Escribe el código aquí
#     for i in range(len(lst)):
#         print(lst[i])

# values(lst)

# print("Welcome to FizzBuzz!")
# n = int(input())

# def fizzbuzz(num: int):
#     for i in range(1, num + 1):
#         if i % 3 == 0 and i % 7 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 7 == 0:
#             print("Buzz")
#         else:
#             print(i)

# fizzbuzz(n)


# n = int(input())

# def sigma(n: int) -> int:
#     total = 0

#     for i in range(1, n + 1):
#         total += i

#     return total

# print(sigma(n))

# result = 0
# for i in range(1,n+1):
#     a = int(input())
#     result += a
# print(result)

# numb = int(input())
# result = 1

# for i in range(1, numb+1):
#     result *= i

# print(result)

# num1 = int(input())
# num2 = int(input())

# for i in range(num1, num2):
#     if i >= 5 and i % 2 == 0:
#         print(f"First even number greater than 5: {i}")
#         break
    

# for j in range(num1, num2):
#     if j % 7 == 0:
#         print(f"First number divisible by 7: {j}")
#         break

# for i in range(5, 10):
#     if i == 7:
#         continue
#     print(i)
#     x=i*2