package pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.FindBy;

public class LoginPage extends BasePage {

    // Locators using different strategies
    @FindBy(id = "UserName")
    private WebElement usernameTxt;

    @FindBy(name = "Password")
    private WebElement passwordTxt;

    @FindBy(className = "btn-info")
    private WebElement loginBtn;

    @FindBy(tagName = "h3")
    private WebElement loginHeader;

    @FindBy(css = "input[type='checkbox']")
    private WebElement rememberMeCheckbox;

    @FindBy(xpath = "//a[contains(text(), 'Forgot Password')]")
    private WebElement forgotPasswordLink;

    public LoginPage(WebDriver driver) {
        super(driver);
    }

    public WebElement getUsernameTxt() {
        return usernameTxt;
    }

    public WebElement getPasswordTxt() {
        return passwordTxt;
    }

    public WebElement getLoginBtn() {
        return loginBtn;
    }

    public WebElement getLoginHeader() {
        return loginHeader;
    }

    public WebElement getRememberMeCheckbox() {
        return rememberMeCheckbox;
    }

    public WebElement getForgotPasswordLink() {
        return forgotPasswordLink;
    }
}
