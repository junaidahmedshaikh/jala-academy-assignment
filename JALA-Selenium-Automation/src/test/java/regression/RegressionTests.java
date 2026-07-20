package regression;

import base.BaseTest;
import org.openqa.selenium.*;
import org.openqa.selenium.interactions.Actions;
import org.testng.Assert;
import org.testng.annotations.Test;
import utilities.LoggerUtility;

import java.net.HttpURLConnection;
import java.net.URL;
import java.util.List;
import java.util.Set;

public class RegressionTests extends BaseTest {

    @Test
    public void testAlertHandling() {
        LoggerUtility.info("Testing Alert Popup actions");
        
        // Switch mock navigate to popup
        driver.get("https://the-internet.herokuapp.com/javascript_alerts");
        
        // Trigger alert popup
        driver.findElement(By.xpath("//button[text()='Click for JS Alert']")).click();
        Alert alert = driver.switchTo().alert();
        LoggerUtility.info("Alert Text captured: " + alert.getText());
        alert.accept();
        
        // Confirm Alert
        driver.findElement(By.xpath("//button[text()='Click for JS Confirm']")).click();
        alert = driver.switchTo().alert();
        alert.dismiss(); // Cancel
    }

    @Test
    public void testWindowAndFrameSwitching() {
        LoggerUtility.info("Testing Window handles and Frame switching");
        driver.get("https://the-internet.herokuapp.com/windows");
        
        String parentWindow = driver.getWindowHandle();
        driver.findElement(By.linkText("Click Here")).click();
        
        Set<String> allWindows = driver.getWindowHandles();
        for (String window : allWindows) {
            if (!window.equals(parentWindow)) {
                driver.switchTo().window(window);
                LoggerUtility.info("Child window title: " + driver.getTitle());
                driver.close();
            }
        }
        driver.switchTo().window(parentWindow);
    }

    @Test
    public void testBrokenLinkChecker() {
        LoggerUtility.info("Checking for broken links in the web page");
        driver.get("https://the-internet.herokuapp.com/");
        List<WebElement> links = driver.findElements(By.tagName("a"));
        
        int brokenLinksCount = 0;
        for (WebElement link : links) {
            String url = link.getAttribute("href");
            if (url != null && url.startsWith("http")) {
                try {
                    HttpURLConnection connection = (HttpURLConnection) new URL(url).openConnection();
                    connection.setRequestMethod("HEAD");
                    connection.connect();
                    int responseCode = connection.getResponseCode();
                    if (responseCode >= 400) {
                        LoggerUtility.warn("Broken Link found: " + url + " with code " + responseCode);
                        brokenLinksCount++;
                    }
                } catch (Exception e) {
                    LoggerUtility.error("Exception checking url: " + url);
                }
            }
        }
        LoggerUtility.info("Total broken links identified: " + brokenLinksCount);
    }
}
