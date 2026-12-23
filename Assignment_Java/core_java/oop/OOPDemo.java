package oop;

// interface

interface Serviceable{
    void service();
}

// abstract class

abstract class Vehicle{
    // encapsulation
    private String brand;
    private int speed;

    public Vehicle (String brand){
        this.brand = brand;
        this.speed = 0;
    }

    public String getBrand(){
        return brand;
    
    }

    public int getSpeed(){
        return speed;
    }

    public void setSpeed(int speed){
        if (speed >= 0){
            this.speed = speed;
        }
    }
    // abstract method

    public abstract void start();

    // concrete method

    public void stop(){
        speed = 0;
        System.out.println(brand + "stopped");

    }
}
// inheritance and interface

class Motorcycle extends Vehicle implements  Serviceable{
    public Motorcycle(String brand) {
        super(brand);
    }

    @Override
    public void start() {
        System.out.println(getBrand() + "motorcycle started.");
    }

    @Override
    public void service(){
        System.out.println("Servicing " + getBrand() + " motorcycle.");
    }
}

class Car extends Vehicle implements Serviceable{
    public Car(String brand){
        super(brand);
    }

    @Override
    public void start() {
        System.out.println(getBrand() + "car started.");
    }

    @Override
    public void service(){
        System.out.println("Servicing" + getBrand() + "car.");
    }
}

public class OOPDemo{
    // compile time polyhmorphism
    public static void display(int speed){
        System.out.println("Speed" + speed + "kmph.");
    }
    public static void display(String brand){
        System.out.println("Brand" + brand);
    }

    // runtime polymorphism
    public static void main(String[] args){
        Vehicle motorcycle = new Motorcycle("Yamaha");
        Vehicle car = new Car("Toyota");

        motorcycle.start();
        motorcycle.setSpeed(80);

        display(motorcycle.getBrand());
        display(motorcycle.getSpeed());
        
        motorcycle.stop();
        System.out.println();

        car.start();
        car.setSpeed(180);

        // interface references

        Serviceable vehicle1 = new Motorcycle("Suzuki");
        Serviceable vehicle2 = new Car("Honda");

        vehicle1.service();
        vehicle2.service();

    }   

}