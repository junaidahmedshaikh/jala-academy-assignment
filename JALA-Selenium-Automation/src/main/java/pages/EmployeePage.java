package pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.FindBy;
import java.util.List;

public class EmployeePage extends BasePage {

    @FindBy(xpath = "//a[text()='Employee']")
    private WebElement employeeMenu;

    @FindBy(xpath = "//a[text()='Create Employee']")
    private WebElement createEmployeeSubMenu;

    @FindBy(id = "FirstName")
    private WebElement firstNameTxt;

    @FindBy(id = "LastName")
    private WebElement lastNameTxt;

    @FindBy(id = "EmailId")
    private WebElement emailTxt;

    @FindBy(id = "MobileNo")
    private WebElement mobileTxt;

    @FindBy(id = "rdbMale")
    private WebElement maleRadioBtn;

    @FindBy(id = "rdbFemale")
    private WebElement femaleRadioBtn;

    @FindBy(name = "rdbGender")
    private List<WebElement> genderRadioGroup;

    @FindBy(id = "chkSkills")
    private List<WebElement> skillsCheckboxGroup;

    @FindBy(id = "CountryId")
    private WebElement countryDropdown;

    @FindBy(id = "CityId")
    private WebElement cityDropdown;

    @FindBy(xpath = "//button[text()='Save']")
    private WebElement saveBtn;

    @FindBy(xpath = "//a[text()='Search Employee']")
    private WebElement searchEmployeeSubMenu;

    @FindBy(id = "Name")
    private WebElement searchNameTxt;

    @FindBy(id = "btnSearch")
    private WebElement searchBtn;

    public EmployeePage(WebDriver driver) {
        super(driver);
    }

    public WebElement getEmployeeMenu() { return employeeMenu; }
    public WebElement getCreateEmployeeSubMenu() { return createEmployeeSubMenu; }
    public WebElement getFirstNameTxt() { return firstNameTxt; }
    public WebElement getLastNameTxt() { return lastNameTxt; }
    public WebElement getEmailTxt() { return emailTxt; }
    public WebElement getMobileTxt() { return mobileTxt; }
    public WebElement getMaleRadioBtn() { return maleRadioBtn; }
    public WebElement getFemaleRadioBtn() { return femaleRadioBtn; }
    public List<WebElement> getGenderRadioGroup() { return genderRadioGroup; }
    public List<WebElement> getSkillsCheckboxGroup() { return skillsCheckboxGroup; }
    public WebElement getCountryDropdown() { return countryDropdown; }
    public WebElement getCityDropdown() { return cityDropdown; }
    public WebElement getSaveBtn() { return saveBtn; }
    public WebElement getSearchEmployeeSubMenu() { return searchEmployeeSubMenu; }
    public WebElement getSearchNameTxt() { return searchNameTxt; }
    public WebElement getSearchBtn() { return searchBtn; }
}
