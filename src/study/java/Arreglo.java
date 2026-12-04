public class Arreglo {
    public static void main(String[] args) {
        int[] numeros = new int[5];
        numeros[0] = 1;
        numeros[1] = 2;
        numeros[3] = 4;
        numeros[4] = 5;

        for (int index=0; index <= numeros.length; index++) {
            System.out.println(numeros[index]);
        }

    }
}
