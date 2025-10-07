package clientbanque;

public class ClientBanque {

    public static void main(String[] args) {
               
        Banque b1;
        b1 = new Banque("SG", "13 Rue Anatole France Levallois");
        Banque b2 = new Banque("LCL", "Cour Blaise Pascal Evry");
        Compte c1 = new Compte("Yasmine", 10000f);
        Compte c2 = new Compte("Livret A", 22000f);
        Client cl1 = new Client("Wassim", "Bizbiz");

        String st1 = b1.toString();
        String st2 = b2.toString();
        // System.out.println(st1);
        // System.out.println(st2);
        // System.out.println("=========================");
        
        Compte a1 = new Compte("Compte Courant", 10000f);
        String monCompte = a1.toString();
        // System.out.println(monCompte);
        b1.ajoutCompte(c1);
        b1.ajoutCompte(c2);
        // System.out.println(b1);
        b1.afficher();
        
        Banque b3 = new Banque("Crédit Mutuel");
        b3.setAddress("37 Rue Gustave COURBET 91100 Corbeil-Essonnes");

    }
}