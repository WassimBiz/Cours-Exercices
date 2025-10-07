package exoformeminimal;

import java.awt.Graphics;

/**
 * Classe pour représenter un cercle.
 */
public class Cercle extends Forme {
    private int rayon;

    public Cercle(Point centre, int rayon) {
        this.addPoint(centre);
        this.rayon = rayon;
    }

    @Override
    public String toString() {
        return "Je suis un cercle, rayon= " + this.rayon;
    }

    @Override
    public void draw(Graphics g) {
        Point centre = this.getPoint(0);
        int diameter = 2 * rayon;
        g.drawOval(centre.getX() - rayon, centre.getY() - rayon, diameter, diameter);
    }
}
