package Exercises.geometry;

public class Circle extends Figure{
    
    double radio;

    public Circle(double radio){
        
    }

    @Override
    double calcularArea() {
    
        return Math.pow(Math.PI,2)  ;
    }
    
}
