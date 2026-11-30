public class Operadores {
    public static void main(String[] args) throws Exception {
        System.out.println("Operadores aritmeticos");
        double a = 5;
        double b = 6;
        double c = a / b;
        System.out.println(c);

        int d = 12;
        int e = d % 2;
        System.out.println(e);

        int f = 5;
        f += 10;
        System.out.println(f);

        System.out.println("Operadores de comparacion");
        boolean ismajor = a > b;
        boolean isminor = a < b;
        boolean isequal = a == b;
        boolean isdiff = a != b;
        System.out.println(ismajor);
        System.out.println(isminor);
        System.out.println(isequal);
        System.out.println(isdiff);

        boolean condition1 = true;
        boolean condition2 = false;

        System.out.println("Operadores logicos");
        boolean resultadoAND = condition1 && condition2;
        boolean resultadoOR = condition1 || condition2;
        boolean resultadoNOT = !condition1;
        System.out.println(resultadoAND);
        System.out.println(resultadoNOT);
        System.out.println(resultadoOR);
    }
}