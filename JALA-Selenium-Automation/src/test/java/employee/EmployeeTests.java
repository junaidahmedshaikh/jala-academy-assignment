package employee;

import base.BaseTest;
import actions.LoginActions;
import actions.EmployeeActions;
import org.openqa.selenium.By;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.Select;
import org.testng.Assert;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;
import pages.EmployeePage;
import utilities.LoggerUtility;

import java.util.List;

public class EmployeeTests extends BaseTest {
    private LoginActions loginActions;
    private EmployeeActions employeeActions;
    private EmployeePage employeePage;

    @BeforeMethod
    public void performLogin() {
        loginActions = new LoginActions(driver);
        employeeActions = new EmployeeActions(driver);
        employeePage = new EmployeePage(driver);
        
        // Log in before editing elements
        loginActions.login("admin@jalaacademy.com", "admin123");
        employeeActions.navigateToCreateEmployee();
    }

    @Test(priority = 1)
    public void testTextBoxOperations() {
        LoggerUtility.info("Verifying TextBox Web Element operations");
        WebElement firstName = employeePage.getFirstNameTxt();
        
        // Typing
        firstName.sendKeys("Alice");
        Assert.assertEquals(firstName.getAttribute("value"), "Alice");
        
        // Clear
        firstName.clear();
        Assert.assertEquals(firstName.getAttribute("value"), "");
        
        // Placeholder check
        String placeholder = firstName.getAttribute("placeholder");
        LoggerUtility.info("Placeholder of First Name: " + placeholder);
        
        // Enabled check
        Assert.assertTrue(firstName.isEnabled());
    }

    @Test(priority = 2)
    public void testRadioButtonsAndCheckboxes() {
        LoggerUtility.info("Verifying Radio Buttons and Checkbox Web Elements");
        
        // Check gender list size
        List<WebElement> radios = employeePage.getGenderRadioGroup();
        LoggerUtility.info("Gender radio elements found: " + radios.size());
        
        // Check default selection
        WebElement maleRadio = employeePage.getMaleRadioBtn();
        Assert.assertFalse(maleRadio.isSelected());
        
        // Select male
        maleRadio.click();
        Assert.assertTrue(maleRadio.isSelected());
    }

    @Test(priority = 3)
    public void testDropdownOperations() {
        LoggerUtility.info("Verifying dropdown combo box elements");
        Select countrySelect = new Select(employeePage.getCountryDropdown());
        
        // Print options
        List<WebElement> options = countrySelect.getOptions();
        LoggerUtility.info("Available Countries count: " + options.size());
        
        // Select by visible text
        countrySelect.selectByVisibleText("India");
        Assert.assertEquals(countrySelect.getFirstSelectedOption().getText(), "India");
        
        // Select by Index
        countrySelect.selectByIndex(1);
        LoggerUtility.info("First Selected Country Name: " + countrySelect.getFirstSelectedOption().getText());
    }
}
