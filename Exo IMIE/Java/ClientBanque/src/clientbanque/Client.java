package clientbanque;

import java.util.ArrayList;

public class Client {
    private String nom;
    private String prenom;
    private Client client;
    private ArrayList<Compte> listeCompte;


    public Client(String cNom, String cPrenom){
        this.nom = cNom;
        this.prenom = cPrenom;

    }
    public void ajoutClient(Client client){
        this.nom = nom;
        this.prenom = prenom;
    }
        @Override
        public String toString(){
            return "Client : nom = " + this.nom + ", adresse = " + this.prenom;
        }
}