/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package exoformeminimal;

/**
 *
 * @author droch
 */
public class ExoFormeMinimal {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        IhmSwing myIhm = new IhmSwing();
        Dessin dessin1 = myIhm.getDessin();
        Forme arcE = new ArcEllipse(new Point(50,50), 100,80,0,180);
	dessin1.addForme(arcE);
        
        Forme E1 = new Rectangle(new Point(100,100), 100,80);
        dessin1.addForme(E1);
        
        dessin1.addForme(new Carre(new Point(150,150), 80));
        dessin1.addForme(new Carre(new Point(150,150), 60));
        dessin1.addForme(new Ellipse(new Point(150,150), 60,40));
        dessin1.addForme(new ArcCercle(new Point(250, 150), 100,60,180));
        dessin1.addForme(new Cercle(new Point(350, 150), 100));
        dessin1.addForme(new Segment(new Point(350, 150),new Point(10,10)));
        
        myIhm.setVisible(true);

    }
    
}
