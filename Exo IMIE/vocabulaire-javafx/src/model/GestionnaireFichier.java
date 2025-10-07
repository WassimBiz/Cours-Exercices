package model;

import java.io.*;
import java.nio.file.*;
import java.util.*;

public class GestionnaireFichier {
    private String nomLangue1;
    private String nomLangue2;
    private List<Mot> listeMots;

    public void lireFichierCSV(String cheminFichier) {
        listeMots = new ArrayList<>();
        try (BufferedReader reader = Files.newBufferedReader(Paths.get(cheminFichier))) {
            String ligne;
            boolean premiereLigne = true;
            while ((ligne = reader.readLine()) != null) {
                String[] parties = ligne.split(";");
                if (premiereLigne) {
                    nomLangue1 = parties[0];
                    nomLangue2 = parties[1];
                    premiereLigne = false;
                } else {
                    listeMots.add(new Mot(parties[0], parties[1]));
                }
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }

    public String getNomLangue1() {
        return nomLangue1;
    }

    public String getNomLangue2() {
        return nomLangue2;
    }

    public List<Mot> getListeMots() {
        return listeMots;
    }
}
