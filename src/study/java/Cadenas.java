public class Cadenas {
    public static void main(String[] args) throws Exception {
        String texto = "esto es un texto asignado a una variable String";
        
        int longitud = texto.length();
        System.out.print(longitud);
        System.out.println("");

        char caracter = texto.charAt(0);
        System.out.println(caracter);

        String Subcadena = texto.substring(5, 16);
        System.out.println(Subcadena);

        String cadenaminuscula = texto.toLowerCase();
        System.out.println(cadenaminuscula);

        String cadenamayuscula = texto.toUpperCase();
        System.out.println(cadenamayuscula);

        int indice = texto.indexOf("variable");
        System.out.println(indice);

        String reemplazado = texto.replace("texto", "parrafo");
        System.out.println(reemplazado);

        boolean contiene = texto.contains("asignado");
        System.out.println("¿Contiene la palabra asignado?: " + contiene);
    }
}
