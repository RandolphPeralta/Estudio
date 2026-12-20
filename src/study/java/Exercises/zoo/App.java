package Exercises.zoo;
public class App {
    public static void main(String[] args) throws Exception {
        
        Animal animal = new Animal("Bestia", 200);
        // Gato gato = new Gato("Glottis", 15);

        System.out.println("El animal llamado " + animal.nombre + " hace:");
        System.out.println(animal.hacerSonido());
        System.out.println(Animal.getCanAnimales());

    }
}
