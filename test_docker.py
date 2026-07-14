import logging
import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


SELENIUM_HOST = os.getenv("SELENIUM_HOST", "localhost")
SELENIUM_PORT = os.getenv("SELENIUM_PORT", "4444")
REMOTE_URL = f"http://{SELENIUM_HOST}:{SELENIUM_PORT}"

SEARCH_URL = os.getenv("SEARCH_URL", "https://duckduckgo.com/")
SEARCH_QUERY = os.getenv("SEARCH_QUERY", "Netology")
PAUSE_BEFORE_QUIT = (
    os.getenv("PAUSE_BEFORE_QUIT", "false").lower() == "true"
)

WAIT_TIMEOUT = 10


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger(__name__)


def test_duckduckgo_search_results() -> None:
    """Verify that DuckDuckGo returns results in remote Chromium."""

    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    logger.info("Connecting to Selenium Grid: %s", REMOTE_URL)

    driver = webdriver.Remote(
        command_executor=REMOTE_URL,
        options=options,
    )

    try:
        driver.get(SEARCH_URL)

        search_input = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.element_to_be_clickable((By.NAME, "q"))
        )

        search_input.clear()
        search_input.send_keys(SEARCH_QUERY)
        search_input.send_keys(Keys.RETURN)

        result_selector = "article[data-nrn='result']"

        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, result_selector)
            )
        )

        results = driver.find_elements(
            By.CSS_SELECTOR,
            result_selector,
        )

        result_count = len(results)

        logger.info("Search query: %s", SEARCH_QUERY)
        logger.info("Search results found: %d", result_count)

        assert result_count > 0, (
            f"No search results were found for query: {SEARCH_QUERY}"
        )

    finally:
        if PAUSE_BEFORE_QUIT:
            input("Press Enter to close the browser session...\n")

        driver.quit()
        logger.info("Remote browser session closed")


if __name__ == "__main__":
    test_duckduckgo_search_results()
