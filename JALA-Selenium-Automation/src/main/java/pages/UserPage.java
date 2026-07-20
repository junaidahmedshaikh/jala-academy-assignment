package pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.FindBy;

public class UserPage extends BasePage {

    @FindBy(id = "userMenu")
    private WebElement userMenu;

    @FindBy(id = "createUser")
    private WebElement createUserBtn;

    public UserPage(WebDriver driver) {
        super(driver);
    }

    public WebElement getUserMenu() {
        return userMenu;
    }

    public WebElement getCreateUserBtn() {
        return createUserBtn;
    }
}
