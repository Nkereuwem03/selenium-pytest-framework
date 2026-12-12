import configparser
import json

config = configparser.ConfigParser()
config.read("configurations/config.ini")


class Read_Config:
    @staticmethod
    def get_base_url() -> str:
        return config.get("application", "base_url")

    @staticmethod
    def get_page_title() -> str:
        return config.get("application", "page_title")

    @staticmethod
    def get_product_list() -> list[dict[str, str | int]]:
        return json.loads(config.get("test_data", "product_list"))
