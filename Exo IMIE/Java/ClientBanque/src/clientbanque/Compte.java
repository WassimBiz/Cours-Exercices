package clientbanque;

public class Compte {
    private String nom;
    private float valeur;
    private Client client;
    private Banque banque;
    
    
    public Compte(String aNom, float aValeur) {
        this.nom = aNom;
        this.valeur = aValeur;
    }
    
    public void ajoutClient(Client client){
        this.client = client;
    }
    
    public void ajoutBanque(Banque banque){
        this.banque = banque;
    }
            
        @Override
        public String toString(){
            return "Compte = (" + this.nom + ", Solde = " + this.valeur + ", client = (" + client + ')';
        }
}