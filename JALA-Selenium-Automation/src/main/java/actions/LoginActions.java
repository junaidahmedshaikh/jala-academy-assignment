package actions;

import org.openqa.selenium.WebDriver;
import pages.LoginPage;

public class LoginActions {
    private LoginPage loginPage;

    public LoginActions(WebDriver driver) {
        this.loginPage = new LoginPage(driver);
    }

    public void login(String username, String password) {
        loginPage.getUsernameTxt().clear();
        loginPage.getUsernameTxt().sendKeys(username);
        loginPage.getPasswordTxt().clear();
        loginPage.getPasswordTxt().sendKeys(password);
        loginPage.getLoginBtn().click();
    }
}
