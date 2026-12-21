package Exercises.geometry;

public class Rectangle extends Figure {
    double lade1;
    double lade2;

    public Rectangle(double lade1, double lade2){

    }

    @Override
    double calcularArea() {
        return lade1*lade2;
    }
    
}
