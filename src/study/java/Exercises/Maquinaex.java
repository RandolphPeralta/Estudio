package Exercises;
import java.util.Scanner;

public class Maquinaex {
    public static void main (String args[]){
        Scanner scanner = new Scanner(System.in);

        System.out.println("Bienvenido a la maquina expendederoa de options");
        System.out.println("Elege una opción: ");
        System.out.println("1 - Café");
        System.out.println("2 - Gaseosa");
        System.out.println("3 - Agua");

        int option = scanner.nextInt();

        switch (option) {
            case 1:
                System.out.println("Saludable");
                break;
            case 2:
                System.out.println("Gaseosa");
                break;
            case 3:
                System.out.println("Energia!");
                break;
            default:
                System.err.println("No es una opcion");
                break;
            }

            if (option <= 4){
                System.out.println("Disfrute su bebida");
            }
            scanner.close();

    }
}
