package exoformeminimal;

import java.awt.Graphics;

/**
 * Classe pour représenter une ellipse.
 */
public class Ellipse extends Forme {
    private int largeur;
    private int hauteur;

    public Ellipse(Point centre, int largeur, int hauteur) {
        this.addPoint(centre);
        this.largeur = largeur;
        this.hauteur = hauteur;
    }

    @Override
    public String toString() {
        return "Je suis une ellipse, largeur= " + this.largeur + ", hauteur= " + this.hauteur;
    }

    @Override
    public void draw(Graphics g) {
        Point centre = this.getPoint(0);
        g.drawOval(centre.getX() - largeur / 2, centre.getY() - hauteur / 2, largeur, hauteur);
    }
}
