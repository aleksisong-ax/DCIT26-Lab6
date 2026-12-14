"""Lab 6 verification: loads the profile-card web app at phone size,
asserts every checklist item, and captures normal + scrolled screenshots."""
import json
import sys
from playwright.sync_api import sync_playwright

URL = "http://localhost:8081"
SHOTS = "/home/user/profile-card/screenshots"

results = {}
console_errors = []
page_errors = []
failed_requests = []

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 390, "height": 844},
                            device_scale_factor=3)
    page.on("console", lambda m: console_errors.append(m.text)
            if m.type == "error" else None)
    page.on("pageerror", lambda e: page_errors.append(str(e)))
    page.on("requestfailed", lambda r: failed_requests.append(
        f"{r.url} :: {r.failure}"))

    page.goto(URL, wait_until="networkidle", timeout=90_000)
    page.wait_for_selector("text=Juan Dela Cruz", timeout=30_000)
    page.wait_for_timeout(2500)  # let images decode

    # --- Header: name + course + circular local image ---
    results["name_visible"] = page.locator("text=Juan Dela Cruz").is_visible()
    results["course_visible"] = page.locator(
        "text=BS Information Technology").first.is_visible()

    imgs = page.eval_on_selector_all(
        "img",
        """els => els.map(e => ({
            src: e.currentSrc || e.src,
            w: e.naturalWidth, h: e.naturalHeight,
            nw: e.clientWidth, nh: e.clientHeight
        }))""")
    results["images"] = imgs
    local = [i for i in imgs if "profile.png" in i["src"]]
    online = [i for i in imgs if "picsum" in i["src"]]
    results["local_image_loaded"] = bool(local) and local[0]["w"] > 0
    results["online_image_loaded"] = bool(online) and online[0]["w"] > 0

    # circular local image: RN-web puts radius on the wrapper div around <img>
    if local:
        radius = page.evaluate(
            """() => {
                const img = document.querySelector("img[src*='profile.png']");
                const wrap = img.parentElement;
                const cs = getComputedStyle(wrap);
                const rect = wrap.getBoundingClientRect();
                return {radius: cs.borderRadius, overflow: cs.overflow,
                        border: cs.border, boxWidth: rect.width};
            }""")
        results["avatar_style"] = radius
        results["avatar_is_circle"] = (
            radius["radius"] not in ("0px", "")
            and radius["overflow"] == "hidden"
            and abs(float(radius["radius"].replace("px", ""))
                    - radius["boxWidth"] / 2) < 1.5)

    # --- ScrollView exists and actually scrolls ---
    scroll_info = page.evaluate(
        """() => {
            const cands = [...document.querySelectorAll('div')]
                .filter(d => d.scrollHeight > d.clientHeight + 40);
            if (!cands.length) return null;
            const el = cands.sort((a,b) => b.scrollHeight - a.scrollHeight)[0];
            return {scrollHeight: el.scrollHeight,
                    clientHeight: el.clientHeight,
                    scrollTop: el.scrollTop,
                    overflowY: getComputedStyle(el).overflowY};
        }""")
    results["scroll_view"] = scroll_info
    results["scrollable"] = scroll_info is not None

    # --- Footer pinned to bottom of viewport ---
    footer = page.locator("text=Profile Card — Laboratory 6")
    results["footer_visible"] = footer.is_visible()
    if footer.count():
        box = footer.first.bounding_box()
        results["footer_box"] = box
        results["footer_at_bottom"] = box is not None and box["y"] + box["height"] > 800

    # --- Hobbies / long content present ---
    results["hobbies_visible_in_dom"] = page.locator(
        "text=Playing basketball").count() > 0
    results["online_caption"] = page.locator(
        "text=Cover photo loaded from the internet").count() > 0

    # --- Screenshot 1: top of screen ---
    page.screenshot(path=f"{SHOTS}/1-top-of-screen.png")

    # --- Screenshot 2: scrolled content ---
    if scroll_info:
        page.evaluate(
            """() => {
                const el = [...document.querySelectorAll('div')]
                    .filter(d => d.scrollHeight > d.clientHeight + 40)
                    .sort((a,b) => b.scrollHeight - a.scrollHeight)[0];
                el.scrollTop = el.scrollHeight;
            }""")
        page.wait_for_timeout(1200)
        results["scrolled_to_bottom"] = page.evaluate(
            """() => {
                const el = [...document.querySelectorAll('div')]
                    .filter(d => d.scrollHeight > d.clientHeight + 40)
                    .sort((a,b) => b.scrollHeight - a.scrollHeight)[0];
                return el.scrollTop > 0;
            }""")
        page.screenshot(path=f"{SHOTS}/2-scrolled-content.png")

    browser.close()

results["console_errors"] = console_errors
results["page_errors"] = page_errors
results["failed_requests"] = failed_requests

print(json.dumps(results, indent=2))

checks = [
    results["name_visible"], results["course_visible"],
    results["local_image_loaded"], results["online_image_loaded"],
    results.get("avatar_is_circle", False),
    results["scrollable"], results["footer_visible"],
    results["footer_at_bottom"], results["hobbies_visible_in_dom"],
    results.get("scrolled_to_bottom", False),
    not console_errors, not page_errors, not failed_requests,
]
print("\nALL CHECKS PASSED" if all(checks) else "\nSOME CHECKS FAILED")
sys.exit(0 if all(checks) else 1)
