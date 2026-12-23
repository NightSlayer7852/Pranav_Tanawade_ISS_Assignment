class Laptop{

    // instance variables
    String brand;
    int ram;
    boolean isPoweredOn;

    // methods
    void powerOn(){
        isPoweredOn = true;
        System.out.println(brand + " laptop is turned on.");
    }

    void displayDetails() {
        System.out.println("Brand: " + brand);
        System.out.println("RAM: " + ram + " GB");
        System.out.println("Powered On: " + isPoweredOn);
    }
}

public class JavaBasics{
    public static void main(String[] args){
        Laptop laptop = new Laptop();

        laptop.brand = "lenovo";
        laptop.ram = 16;

        laptop.powerOn();
        laptop.displayDetails();

    }
}
