package Exercises;

public class BMIindex {
    public static void main(String args[]){
        int mass = 87;
        double height = 1.80;
        double BMI = mass / Math.pow(height, 2);
        System.out.println("La persona tiene masa: " + mass + " kilogramos y esatura " + height + " metros");
        if (BMI<16) {
            System.out.println("La persona tiene delgadez severa");
        } else if (BMI < 17) {
            System.out.println("La persona tiene delgadez moderada.");
        } else if (BMI < 18.5) {
            System.out.println("La persona tiene delgadez leve.");
        } else if (BMI < 25) {
            System.out.println("La persona tiene peso normal.");
        } else if (BMI < 30) {
            System.out.println("La persona tiene sobrepeso.");
        } else if (BMI < 35) {
            System.out.println("La persona tiene obesidad leve.");
        } else if (BMI < 40) {
            System.out.println("La persona tiene obesidad media.");
        } else {
            System.out.println("La persona tiene obesidad mórbida.");
        }
    }
}
