package pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.FindBy;

public class SettingsPage extends BasePage {

    @FindBy(id = "settingsMenu")
    private WebElement settingsMenu;

    public SettingsPage(WebDriver driver) {
        super(driver);
    }

    public WebElement getSettingsMenu() {
        return settingsMenu;
    }
}
