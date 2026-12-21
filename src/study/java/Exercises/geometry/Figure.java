package Exercises.geometry;

public abstract class Figure {
    
    abstract double calcularArea();
    
    void imprimirInformacion(){
        System.out.println("Esta informacion viene desde la clase abstraccta");
    }
}
