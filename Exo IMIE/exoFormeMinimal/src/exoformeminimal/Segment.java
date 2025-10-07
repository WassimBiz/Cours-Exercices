package exoformeminimal;

import java.awt.Graphics;

/**
 * Classe pour représenter un segment.
 */
public class Segment extends Forme {
    private Point p1;
    private Point p2;

    /**
     * Constructeur pour créer un segment.
     * @param p1 Le point de départ du segment.
     * @param p2 Le point d'arrivée du segment.
     */
    public Segment(Point p1, Point p2) {
        this.p1 = p1;
        this.p2 = p2;
        this.addPoint(p1);
        this.addPoint(p2);
    }

    @Override
    public String toString() {
        return + p1.getX() + "," + p1.getY() + "] à [" + p2.getX() + "," + p2.getY() + "]";
    }

    @Override
    public void draw(Graphics g) {
        g.drawLine(p1.getX(), p1.getY(), p2.getX(), p2.getY());
    }
}
