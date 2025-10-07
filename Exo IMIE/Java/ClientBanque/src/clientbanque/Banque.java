package clientbanque;

import java.util.ArrayList;

public class Banque {
    private String nom;
    private String address;
    private ArrayList<Compte> listeCompte;
    
    public Banque(String nom, String address){
        this.nom = nom;
        this.address = address;
        this.listeCompte = new ArrayList<Compte>();
    }
    
    public Banque(String nom){
        this.nom = nom;
    }

    public String getAddress() {
        return address;
    }

    public void setAddress(String address) {
        if(address != null && address.length() > 10){ // Condition pour accepter une addresse
            this.address = address;

        }
    }
    
   
    public void ajoutCompte(Compte compte){
        this.listeCompte.add(compte);
    }
    
    
    @Override
        public String toString(){
            return "Banque : nom = " + this.nom + ", adresse = " + this.address;
        }   
        
    public void afficher() {
        System.out.println("Banque : nom = " + this.nom + ", adresse = " + this.address);
        for (Compte unCompte : this.listeCompte){ 
            System.out.println("\n" + unCompte.toString());
        }
    }
}