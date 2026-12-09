#!/usr/bin/env python3
"""
browser_use_engine.py - Autonomous Vision & Bounding-Box Navigation Engine for 'browser-use' skill.

Supports two operational modes:
1. Standalone Autonomous Agent: Uses browser-use library + LLM to run multi-step goal navigation.
2. Step-by-Step Vision Bridge: Emits numbered bounding-box tagged screenshots and coordinates
   back to the parent agent (Anti-Gravity, OpenCode, Codex) so the parent agent can drive the session.
"""

import os
import tempfile
import sys
import json
import asyncio
from typing import Dict, Any, Optional
from pathlib import Path

# JavaScript to draw interactive bounding boxes on DOM elements
INJECT_BOUNDING_BOXES_JS = """
(() => {
    // Remove existing overlays
    const existing = document.getElementById('browser-use-overlay-container');
    if (existing) existing.remove();

    const container = document.createElement('div');
    container.id = 'browser-use-overlay-container';
    container.style.position = 'fixed';
    container.style.top = '0';
    container.style.left = '0';
    container.style.width = '100vw';
    container.style.height = '100vh';
    container.style.pointerEvents = 'none';
    container.style.zIndex = '2147483647';
    document.body.appendChild(container);

    const interactiveSelectors = [
        'a[href]', 'button', 'input:not([type="hidden"])', 'select', 'textarea',
        '[role="button"]', '[role="link"]', '[role="tab"]'
    ];

    const elements = Array.from(document.querySelectorAll(interactiveSelectors.join(',')));
    const tagged = [];
    let counter = 1;

    for (const el of elements) {
        const rect = el.getBoundingClientRect();
        if (rect.width > 12 && rect.height > 12 && rect.bottom > 0 && rect.top < window.innerHeight) {
            const box = document.createElement('div');
            box.style.position = 'absolute';
            box.style.border = '2px solid #ef4444';
            box.style.backgroundColor = 'rgba(239, 68, 68, 0.1)';
            box.style.left = `${rect.left}px`;
            box.style.top = `${rect.top}px`;
            box.style.width = `${rect.width}px`;
            box.style.height = `${rect.height}px`;

            const label = document.createElement('span');
            label.innerText = `${counter}`;
            label.style.position = 'absolute';
            label.style.top = '-16px';
            label.style.left = '0';
            label.style.backgroundColor = '#ef4444';
            label.style.color = '#ffffff';
            label.style.fontSize = '10px';
            label.style.fontWeight = 'bold';
            label.style.padding = '1px 3px';
            label.style.borderRadius = '2px';
            box.appendChild(label);

            container.appendChild(box);
            tagged.push({
                index: counter,
                tag: el.tagName.toLowerCase(),
                text: (el.innerText || el.value || el.placeholder || '').trim().slice(0, 40),
                box: { x: Math.round(rect.x), y: Math.round(rect.y), w: Math.round(rect.width), h: Math.round(rect.height) }
            });
            counter++;
        }
    }
    return tagged;
})()
"""


class BrowserUseEngine:
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.browser = None
        self.page = None

    async def run_autonomous_goal(self, url: str, goal: str, allow_model: bool = False) -> Dict[str, Any]:
        """Attempts to run full browser-use library if LLM credentials exist."""
        has_api_key = any(k in os.environ for k in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY"])
        
        if allow_model and has_api_key:
            try:
                from browser_use import Agent
                from langchain_openai import ChatOpenAI
                # Autonomous run
                agent = Agent(task=f"Go to {url} and {goal}", llm=ChatOpenAI(model="gpt-4o-mini"))
                history = await agent.run()
                return {
                    "engine": "browser-use-autonomous",
                    "status": "completed",
                    "summary": str(history.final_result() if hasattr(history, "final_result") else history)
                }
            except Exception as e:
                # Fall back to interactive vision tagging
                pass

        # Interactive Step-by-Step Vision Tagging Mode (Zero extra API key needed)
        from playwright.async_api import async_playwright
        pw = await async_playwright().start()
        browser = await pw.chromium.launch(headless=self.headless, chromium_sandbox=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        
        try:
            await page.goto(url, wait_until="domcontentloaded", timeout=30000)
            await page.wait_for_timeout(1000)
            
            tagged_elements = await page.evaluate(INJECT_BOUNDING_BOXES_JS)
            screenshot_path = Path(tempfile.mkdtemp(prefix="agent-os-browser-")) / "tagged.png"
            await page.screenshot(path=str(screenshot_path))

            return {
                "engine": "browser-use-vision-bridge",
                "url": url,
                "goal": goal,
                "interactive_elements_count": len(tagged_elements),
                "tagged_elements": tagged_elements[:30],
                "screenshot": str(screenshot_path),
                "instructions_for_agent": "Inspect the tagged screenshot and issue a click/fill command using element index numbers."
            }
        finally:
            await browser.close()
            await pw.stop()


async def run_browser_use_task(url: str, goal: str, headless: bool = True, allow_model: bool = False) -> Dict[str, Any]:
    engine = BrowserUseEngine(headless=headless)
    return await engine.run_autonomous_goal(url, goal, allow_model=allow_model)


if __name__ == "__main__":
    url_arg = sys.argv[1] if len(sys.argv) > 1 else "https://news.ycombinator.com"
    goal_arg = sys.argv[2] if len(sys.argv) > 2 else "Explore the top stories"
    res = asyncio.run(run_browser_use_task(url_arg, goal_arg))
    print(json.dumps(res, indent=2))
