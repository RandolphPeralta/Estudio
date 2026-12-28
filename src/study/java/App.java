import java.util.ArrayList;
import java.util.List;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.Set;
import java.util.TreeSet;

public class App {
    public static void main(String[] args) throws Exception {

        // Set<String> superheroes = new HashSet<>();
        List<String> superheroes = new ArrayList<>();
        superheroes.add("Superman");
        superheroes.add("Flash");
        superheroes.add("Batman");
        superheroes.add("Wonderwoman");

        if (superheroes.contains("Superman")){
            System.out.println("Superman esta en la fiesta");
        } else {
            System.out.println("Superman NO esta en la fiesta");
        }

        superheroes.remove("Batman");

        if (superheroes.isEmpty()){
            System.out.println("La fiesta esta vacia");
        }

        for (String superheroe : superheroes) {
            System.out.println(superheroe);
        }
        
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