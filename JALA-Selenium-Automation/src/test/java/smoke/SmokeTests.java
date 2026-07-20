package smoke;

import base.BaseTest;
import org.openqa.selenium.By;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.interactions.Actions;
import org.testng.Assert;
import org.testng.annotations.Test;
import utilities.LoggerUtility;

public class SmokeTests extends BaseTest {

    @Test(groups = "smoke")
    public void verifyBasicSmokeSuite() {
        LoggerUtility.info("Executing JALA Smoke suite verify elements");
        WebElement user = driver.findElement(By.id("UserName"));
        Assert.assertTrue(user.isDisplayed());
        Assert.assertTrue(user.isEnabled());
    }

    @Test
    public void testMouseActions() {
        LoggerUtility.info("Executing mouse action suite");
        driver.get("https://the-internet.herokuapp.com/hovers");
        
        Actions actions = new Actions(driver);
        WebElement profile1 = driver.findElement(By.xpath("(//img[@alt='User Avatar'])[1]"));
        
        // Hover Action
        actions.moveToElement(profile1).perform();
        WebElement viewProfileLink = driver.findElement(By.linkText("View profile"));
        Assert.assertTrue(viewProfileLink.isDisplayed());
    }
}
