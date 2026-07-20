# JALA Academy Selenium Automation Framework

This is a professional, production-ready Page Object Model (POM) Automation Framework built using Selenium, Java, TestNG, Maven, Extent Reports, Apache POI, and Log4j2.

## Framework Architecture

* **POM Design Pattern**: Page Objects separate page locators (via Page Factory `@FindBy` annotations) from test scripts.
* **Test Base Class**: `BaseTest` initializes drivers via `DriverFactory` and manages standard setup and tear-down parameters.
* **Robust Utilities**: Contains ConfigReader, WaitHelper, ScreenshotUtility, ExcelUtility, and LoggerUtility.
* **Reporting & Logs**: Integration of Log4j2 logs and beautiful interactive ExtentReports (spark reporters).

## Project Directory Layout

```text
JALA-Selenium-Automation/
│
├── src/main/java/              # Core Source Code Classes
│   ├── base/                   # WebDriver managers & Factory classes
│   ├── pages/                  # Page Factory locators & constructors
│   ├── actions/                # Action triggers on WebElements
│   ├── utilities/              # Excel parser, waits, screenshots, configs
│   └── reports/                # Extent report listeners implementation
│
├── src/test/java/              # Test Suites
│   ├── base/                   # Base Test Suite setup hooks
│   ├── login/                  # Login scenario scripts (Id, CSS, XPath, Tag)
│   ├── employee/               # TextBox, checkbox, select operations
│   ├── regression/             # Alerts, multi-windows, frames, broken links
│   └── smoke/                  # Hover operations and element checks
│
├── src/test/resources/         # Configs, Logger XMLs, and Data Excel sheets
│   ├── config.properties       
│   ├── testdata.xlsx           
│   └── log4j2.xml              
│
├── testng.xml                  # Suite Runner runner config
└── pom.xml                     # Maven dependency script
```

## Running the Automation Suites

Ensure you have Java JDK 8+ and Apache Maven installed.

### Execute all test suits via Maven CLI:
```bash
mvn clean test
```

### Execute target test XML runner:
```bash
mvn test -DsuiteXmlFile=testng.xml
```
