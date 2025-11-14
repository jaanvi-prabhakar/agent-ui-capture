import os
from pathlib import Path

from playwright.sync_api import sync_playwright

from agent.capture import capture_checkpoint
from agent.heuristics import wait_app_ready


def run_task(app_name: str, task: str, out_dir: Path):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=os.getenv("HEADLESS", "false").lower() == "true")
        page = browser.new_page(viewport={"width": 1366, "height": 900})
        if app_name == "linear":
            url = "https://linear.app/"
        elif app_name == "notion":
            url = "https://www.notion.so"
        else:
            raise ValueError(f"Unkown app {app_name}")

        page.goto(url)
        wait_app_ready(page)
        capture_checkpoint(page, out_dir, step=0, note="app_home")

        # TODO: call planner to break task into steps and act stepwise
        # For now, just a placeholder checkpoint to verify setup

        capture_checkpoint(page, out_dir, step=1, note="placeholder")

        browser.close()
