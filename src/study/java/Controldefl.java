public class Controldefl {
    public static void main(String[] args){
        int i;

        for (i=1; i<=10; i++){
            System.out.println(i);
            if(i==5){
                // break; // nos sirve para cortar el bucle directamente
                // continue; // nos sirve para no continuar en el item deseado y seguir en el bucle o mejor dicho 
                            // "Salta las lineas que continuan del scope"
                return;  //se corta el bucle
            }
            System.out.println(i);
        }
    }
}
