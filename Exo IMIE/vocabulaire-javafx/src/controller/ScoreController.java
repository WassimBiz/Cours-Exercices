package controller;

import javafx.fxml.FXML;
import javafx.fxml.FXMLLoader;
import javafx.scene.Scene;
import javafx.scene.control.Label;
import javafx.stage.Stage;

import java.io.IOException;

public class ScoreController {

    @FXML
    private Label scoreLabel;

    public void setScore(int correct, int total) {
        double pourcentage = ((double) correct / total) * 100;
        scoreLabel.setText("Votre score : " + correct + " / " + total +
                " (" + String.format("%.1f", pourcentage) + "%)");
    }

    @FXML
    public void retourAccueil() throws IOException {
        FXMLLoader loader = new FXMLLoader(getClass().getResource("/view/accueil.fxml"));
        Scene scene = new Scene(loader.load(), 800, 600);
        Stage stage = (Stage) scoreLabel.getScene().getWindow();
        stage.setScene(scene);
    }
}
