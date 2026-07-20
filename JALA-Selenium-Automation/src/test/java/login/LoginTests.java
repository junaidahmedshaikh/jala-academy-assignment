package login;

import base.BaseTest;
import org.openqa.selenium.By;
import org.openqa.selenium.WebElement;
import org.testng.Assert;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;
import utilities.ExcelUtility;
import utilities.LoggerUtility;

public class LoginTests extends BaseTest {

    @Test(priority = 1, groups = "smoke")
    public void loginUsingIdLocator() {
        LoggerUtility.info("Executing login using ID Locator");
        WebElement user = driver.findElement(By.id("UserName"));
        WebElement pass = driver.findElement(By.name("Password"));
        WebElement submit = driver.findElement(By.className("btn-info"));
        
        user.sendKeys("admin@jalaacademy.com");
        pass.sendKeys("admin123");
        submit.click();
        
        // Assert redirected to home page
        Assert.assertTrue(driver.getCurrentUrl().contains("Home") || driver.getPageSource().contains("Logout"));
    }

    @Test(priority = 2)
    public void loginUsingCssSelector() {
        LoggerUtility.info("Executing login using CSS Selector");
        driver.findElement(By.cssSelector("#UserName")).sendKeys("admin@jalaacademy.com");
        driver.findElement(By.cssSelector("input[name='Password']")).sendKeys("admin123");
        driver.findElement(By.cssSelector(".btn-info")).click();
        
        Assert.assertTrue(driver.getCurrentUrl().contains("Home") || driver.getPageSource().contains("Logout"));
    }

    @Test(priority = 3)
    public void loginUsingXpath() {
        LoggerUtility.info("Executing login using XPath");
        driver.findElement(By.xpath("//input[@id='UserName']")).sendKeys("admin@jalaacademy.com");
        driver.findElement(By.xpath("//input[@name='Password']")).sendKeys("admin123");
        driver.findElement(By.xpath("//button[contains(@class, 'btn-info')]")).click();
        
        Assert.assertTrue(driver.getCurrentUrl().contains("Home") || driver.getPageSource().contains("Logout"));
    }

    @Test(priority = 4)
    public void loginUsingTagName() {
        LoggerUtility.info("Executing login using TagName & Name");
        WebElement user = driver.findElement(By.tagName("input")); // Assumes first input is username
        user.sendKeys("admin@jalaacademy.com");
        driver.findElement(By.name("Password")).sendKeys("admin123");
        driver.findElement(By.className("btn-info")).click();
        
        Assert.assertTrue(driver.getCurrentUrl().contains("Home") || driver.getPageSource().contains("Logout"));
    }

    @Test(priority = 5, dataProvider = "excelLoginData")
    public void loginDataDrivenExcel(String username, String password) {
        LoggerUtility.info("Executing Excel Data Driven Login Test for: " + username);
        driver.findElement(By.id("UserName")).sendKeys(username);
        driver.findElement(By.name("Password")).sendKeys(password);
        driver.findElement(By.className("btn-info")).click();
        
        // Soft assert for invalid login check
        Assert.assertTrue(driver.getCurrentUrl().contains("Home") || driver.getPageSource().contains("Invalid"));
    }

    @DataProvider(name = "excelLoginData")
    public Object[][] getExcelData() {
        // Reads rows from 'LoginData' sheet inside testdata.xlsx
        return ExcelUtility.getTestData("LoginData");
    }
}
