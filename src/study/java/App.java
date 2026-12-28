import java.util.Scanner;

// import java.util.ArrayList;
// import java.util.List;
// import java.util.HashSet;
// import java.util.LinkedHashSet;
// import java.util.LinkedList;
// import java.util.Set;
// import java.util.TreeSet;
// import java.util.Vector;

import java.util.Map;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.TreeMap;

public class App {
    public static void main(String[] args) throws Exception {
         Scanner sc = new Scanner(System.in);
        System.out.println("Bienvenido a la verdureria");
        Map<String, Double> inventario = new LinkedHashMap<>();
        
        inventario.put("Banana", 0.89);
        inventario.put("Tomate", 0.75);
        inventario.put("Aguacate", 0.95);
        inventario.put("Banana", 0.89);
        inventario.put("Pimiento", 0.87);

        //.keySet() me da un arreglo con las keys
        System.out.println("Este es el inventario: ");
        for (String fruta : inventario.keySet()) {
                                                // con el .get() puedo acceder al valor
            System.out.println(fruta + ": $" + inventario.get(fruta));
        }

        System.out.print("¿Que fruta o verdura busca? ");
        String frutaBuscada = sc.nextLine();
        System.out.println("Se acerca un cliente y nos pide la siguiente fruta: " + frutaBuscada);

        if (inventario.containsKey(frutaBuscada)) {
                System.out.println(frutaBuscada + " está en el inventario, encantados le vendemos");        
        } else {
                System.out.println("Lamentablemente nos quedamos sin " + frutaBuscada); 
        }

        String sinStock = "Frutilla";
        inventario.remove(sinStock);

        System.out.println("Nos hemos quedado sin: " + sinStock);

        System.out.println("La cantidad de mercaderia es: " + inventario.size());
        sc.close();

        //-------------------------------------
        
        // Set<String> superheroes = new HashSet<>();
        // List<String> superheroes = new Vector<>();
        // superheroes.add("Superman");
        // superheroes.add("Flash");
        // superheroes.add("Batman");
        // superheroes.add("Wonderwoman");

        // if (superheroes.contains("Superman")){
        //     System.out.println("Superman esta en la fiesta");
        // } else {
        //     System.out.println("Superman NO esta en la fiesta");
        // }

        // superheroes.remove(2);

        // if (superheroes.isEmpty()){
        //     System.out.println("La fiesta esta vacia");
        // }

        // superheroes.add("Batman");
        // superheroes.set(3, "Gatubela");

        // for (String superheroe : superheroes) {
        //     System.out.println(superheroe);
        // }
        
        //------------------------------------------------------------
        // double numero1 = 5;
        // double numero2 = 2;
        // double resultado;

        // // System.out.println(numero1/numero2);
        // // System.out.println("Esto va después del error");

        // try {
        //     resultado = numero1/numero2;
        //     System.out.println(resultado);
        // } catch (Exception e) {
        //     e.printStackTrace();
        //     System.out.println("Esto va después de la excepcion");
        // }

    }
}