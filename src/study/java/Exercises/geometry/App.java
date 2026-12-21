package Exercises.geometry;

public class App {
    public static void main(String[] args) throws Exception {

    Circle circle = new Circle(10);
    Rectangle rectangle = new Rectangle(8, 6);

    circle.imprimirInformacion();
    System.out.println("El area del circulo es: " + circle.calcularArea());
    rectangle.imprimirInformacion();
    System.out.println("El area del rectangulo es: " + rectangle.calcularArea());

    }
    
}
