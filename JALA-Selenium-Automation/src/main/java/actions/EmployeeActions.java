package actions;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.Select;
import pages.EmployeePage;

public class EmployeeActions {
    private EmployeePage employeePage;

    public EmployeeActions(WebDriver driver) {
        this.employeePage = new EmployeePage(driver);
    }

    public void navigateToCreateEmployee() {
        employeePage.getEmployeeMenu().click();
        employeePage.getCreateEmployeeSubMenu().click();
    }

    public void fillEmployeeDetails(String fName, String lName, String email, String mobile, String gender, String country) {
        employeePage.getFirstNameTxt().sendKeys(fName);
        employeePage.getLastNameTxt().sendKeys(lName);
        employeePage.getEmailTxt().sendKeys(email);
        employeePage.getMobileTxt().sendKeys(mobile);
        
        if (gender.equalsIgnoreCase("male")) {
            employeePage.getMaleRadioBtn().click();
        } else {
            employeePage.getFemaleRadioBtn().click();
        }
        
        Select selectCountry = new Select(employeePage.getCountryDropdown());
        selectCountry.selectByVisibleText(country);
    }

    public void clickSave() {
        employeePage.getSaveBtn().click();
    }
}
