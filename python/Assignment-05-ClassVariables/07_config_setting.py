"""

Title: Configuration Settings using Class Variables
"""


class AppConfig:
    # Class variables representing global configuration settings
    app_mode = "Development"
    database_url = "dev_db_url"

    def __init__(self, instance_name):
        self.instance_name = instance_name

    def display_info(self):
        print(f"{self.instance_name} Config: DB = {self.database_url}, Mode = {self.app_mode}")


def main():
    # Instantiate two app instances
    app_1 = AppConfig("Application 1")
    app_2 = AppConfig("Application 2")

    print("Initial Config:")
    print(f"App Mode: {AppConfig.app_mode}")
    print(f"Database URL: {AppConfig.database_url}")
    app_1.display_info()
    app_2.display_info()
    print()

    print("Updating Configuration to Production...\n")
    # Change configurations at class level
    AppConfig.app_mode = "Production"
    AppConfig.database_url = "prod_db_url"

    print("Updated Config:")
    print(f"App Mode: {AppConfig.app_mode}")
    print(f"Database URL: {AppConfig.database_url}")
    app_1.display_info()
    app_2.display_info()


if __name__ == "__main__":
    main()
