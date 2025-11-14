from playwright.sync_api import Page


def wait_app_ready(page: Page, timeout_ms: int = 10000):
    page.wait_for_load_state("networkidle", timeout=timeout_ms)
