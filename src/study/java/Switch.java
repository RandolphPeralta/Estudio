public class Switch {
    public static void main(String args[]){
        String bebida = "Agua";

        switch (bebida) {
            case "Bebida":
                System.out.println("Saludable");
                break;
            case "Gaseosa":
                System.out.println("Gaseosa");
                break;
                
            default:
                System.err.println("No es una bebida");
                break;
            }
    }
    
}
