package controller;

import javafx.fxml.FXML;
import javafx.fxml.FXMLLoader;
import javafx.scene.Scene;
import javafx.scene.control.Button;
import javafx.stage.Stage;
import model.GestionnaireFichier;

import java.io.IOException;

public class AccueilController {

    private final GestionnaireFichier gestionnaire = new GestionnaireFichier();
    private boolean fichierLu = false;

    @FXML
    private Button commencerButton;

    @FXML
    public void lireFichier() {
        gestionnaire.lireFichierCSV("data/mots.csv");
        fichierLu = true;
        commencerButton.setDisable(false);
    }

    @FXML
    public void commencerJeu() throws IOException {
        FXMLLoader loader = new FXMLLoader(getClass().getResource("/view/jeu.fxml"));
        Scene scene = new Scene(loader.load(), 800, 600);
        Stage stage = (Stage) commencerButton.getScene().getWindow();
        stage.setScene(scene);
    }
}
