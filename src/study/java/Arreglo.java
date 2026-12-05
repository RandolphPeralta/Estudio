public class Arreglo {
    public static void main(String[] args) {
        // int[] numeros = new int[5];
        // numeros[0] = 1;
        // numeros[1] = 2;
        // numeros[3] = 4;
        // numeros[4] = 5;

        // tipo nombre   indices
        //dato           0  1  2  3  4
        int[] numeros = {10,20,30,40,50};

        // numeros[2] = 70;

        int indice = 0;
        for(int numero: numeros){
            System.out.println(numero);
            System.out.println(indice);
            indice++;
        }

        for (int index=0; index <= numeros.length; index++) {
            System.out.println(numeros[index]);
        }

        // String palabra = "Abecedario";

        // System.out.println(palabra.length());

    }
}
