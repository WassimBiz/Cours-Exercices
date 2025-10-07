package exoformeminimal;

import java.awt.Graphics;

/**
 * Classe pour représenter un arc de cercle.
 */
public class ArcCercle extends Forme {
    private int rayon;
    private int angleDepart;
    private int angleArc;

    public ArcCercle(Point centre, int rayon, int angleDepart, int angleArc) {
        this.addPoint(centre);
        this.rayon = rayon;
        this.angleDepart = angleDepart;
        this.angleArc = angleArc;
    }

    @Override
    public String toString() {
        return "Je suis un arc de cercle, rayon= " + this.rayon + ", angle de départ= " + this.angleDepart + ", angle d'arc= " + this.angleArc;
    }

    @Override
    public void draw(Graphics g) {
        Point centre = this.getPoint(0);
        int diameter = 2 * rayon;
        g.drawArc(centre.getX() - rayon, centre.getY() - rayon, diameter, diameter, angleDepart, angleArc);
    }
}
