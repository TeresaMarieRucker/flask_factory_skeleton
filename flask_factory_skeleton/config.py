class BaseConfig:
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    APP_NAME = "Off-Road Gear Tracker"


class DevelopmentConfig(BaseConfig):
    DEBUG = True


class TestingConfig(BaseConfig):
    TESTING = True
    DEBUG = False


class ProductionConfig(BaseConfig):
    DEBUG = False
