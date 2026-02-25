class Persona {

    String nombre;
    int edad;

    // Constructor
    Persona(String nombre, int edad) {
        this.nombre = nombre;
        this.edad = edad;
    }

    // Método
    void saludar() {
        System.out.println("Hola, me llamo " + nombre + " y tengo " + edad + " años");
    }
}

public class Main {

    public static void main(String[] args) {

        // Instanciación de objeto
        Persona p1 = new Persona("Leonardo", 22);
        p1.saludar();

    }
}
