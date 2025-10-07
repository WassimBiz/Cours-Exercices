import javafx.application.Application;
import javafx.fxml.FXMLLoader;
import javafx.scene.Scene;
import javafx.stage.Stage;

public class Main extends Application {
    @Override
    public void start(Stage stage) throws Exception {
        FXMLLoader loader = new FXMLLoader(getClass().getResource("view/accueil.fxml"));
        Scene scene = new Scene(loader.load(), 800, 600); // agrandi
        stage.setScene(scene);
        stage.setTitle("Application de Vocabulaire");
        stage.show();
    }

    public static void main(String[] args) {
        launch(args);
    }
}
