package controller;

import javafx.fxml.FXML;
import javafx.fxml.FXMLLoader;
import javafx.scene.Scene;
import javafx.scene.control.*;
import javafx.scene.layout.HBox;
import javafx.scene.layout.VBox;
import javafx.stage.Stage;
import model.GestionnaireFichier;
import model.Mot;

import java.io.IOException;
import java.util.*;

public class JeuController {

    @FXML private VBox listeMotsBox;

    private GestionnaireFichier gestionnaire = new GestionnaireFichier();
    private List<Mot> listeMots;
    private Map<Mot, ComboBox<String>> reponses = new HashMap<>();

    @FXML
    public void initialize() {
        gestionnaire.lireFichierCSV("data/mots.csv");
        listeMots = gestionnaire.getListeMots();
        listeMotsBox.getChildren().clear();
        reponses.clear();

        List<String> traductionsMelangees = new ArrayList<>();
        for (Mot mot : listeMots) {
            traductionsMelangees.add(mot.getLangue2());
        }
        Collections.shuffle(traductionsMelangees);

        for (Mot mot : listeMots) {
            HBox ligne = new HBox(10);
            Label motLabel = new Label(mot.getLangue1());
            ComboBox<String> combo = new ComboBox<>();
            combo.getItems().addAll(traductionsMelangees);
            ligne.getChildren().addAll(motLabel, combo);
            listeMotsBox.getChildren().add(ligne);
            reponses.put(mot, combo);
        }
    }

    @FXML
    public void afficherScore() throws IOException {
        int score = 0;
        for (Mot mot : listeMots) {
            String reponse = reponses.get(mot).getValue();
            if (reponse != null && reponse.equals(mot.getLangue2())) {
                score++;
            }
        }

        FXMLLoader loader = new FXMLLoader(getClass().getResource("/view/score.fxml"));
        Scene scene = new Scene(loader.load(), 800, 600);
        ScoreController controller = loader.getController();
        controller.setScore(score, listeMots.size());

        Stage stage = (Stage) listeMotsBox.getScene().getWindow();
        stage.setScene(scene);
    }
}
