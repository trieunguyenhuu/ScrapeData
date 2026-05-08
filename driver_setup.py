import undetected_chromedriver as uc

def create_driver():
    options = uc.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--lang=vi-VN")
    driver = uc.Chrome(options=options, version_main=147)
    return driver