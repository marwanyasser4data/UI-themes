from apify_client import ApifyClient
import json
from pathlib import Path
from datetime import datetime
from openai import OpenAI
import dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent

dotenv_path = BASE_DIR / ".env"

dotenv.load_dotenv(dotenv_path=dotenv_path)

client_openai = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def extract_company_name(text: str) -> str:
    """
    Uses GPT-4o-mini to extract the company name from Saudi Exchange profile text.
    Returns only the company name, nothing else.
    """
    response = client_openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You extract company names from Saudi Exchange company profile text."
            },
            {
                "role": "user",
                "content": (
                    "From the following text, extract ONLY the official company name.\n"
                    "Return only the name, no explanations, no extra text.\n\n"
                    f"{text}"
                )
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


# Timestamp up to the hour
time_stamp = datetime.now().strftime("%Y-%m-%d %H:00")

# Initialize the ApifyClient with your API token
client = ApifyClient(os.getenv('APIFY_KEY'))

# Prepare the Actor input
run_input = {
  "aggressivePrune": False,
  "blockMedia": True,
  "clickElementsCssSelector": "[aria-expanded=\"false\"]",
  "clientSideMinChangePercentage": 15,
  "crawlerType": "playwright:adaptive",
  "debugLog": False,
  "debugMode": False,
  "expandIframes": True,
  "ignoreCanonicalUrl": False,
  "ignoreHttpsErrors": False,
  "includeUrlGlobs": [
    {
      "glob": "https://www.saudiexchange.sa/wps/portal/saudiexchange/hidden/company-profile-main/!ut/p/z1/04_Sj9CPykssy0xPLMnMz0vMAfIjo8ziTR3NDIw8LAz83d2MXA0C3SydAl1c3Q0NvE30I4EKzBEKDMKcTQzMDPxN3H19LAzdTU31w8syU8v1wwkpK8hOMgUA-oskdg!!/?companySymbol=*"
    }
  ],
  "keepUrlFragments": False,
  "proxyConfiguration": {
    "useApifyProxy": True
  },
  "readableTextCharThreshold": 100,
  "removeCookieWarnings": True,
  "removeElementsCssSelector": "nav, footer, script, style, noscript, svg, img[src^='data:'],\n[role=\"alert\"],\n[role=\"banner\"],\n[role=\"dialog\"],\n[role=\"alertdialog\"],\n[role=\"region\"][aria-label*=\"skip\" i],\n[aria-modal=\"true\"]",
  "renderingTypeDetectionPercentage": 10,
  "respectRobotsTxtFile": True,
  "saveFiles": False,
  "saveHtml": False,
  "saveHtmlAsFile": False,
  "saveMarkdown": True,
  "saveScreenshots": False,
  "signHttpRequests": False,
  "startUrls": [
    {
      "url": "https://www.saudiexchange.sa/"
    }
  ],
  "storeSkippedUrls": False,
  "useLlmsTxt": False,
  "useSitemaps": False,
  "excludeUrlGlobs": [],
  "maxCrawlDepth": 20,
  "maxCrawlPages": 9999999,
  "initialConcurrency": 0,
  "maxConcurrency": 200,
  "customHttpHeaders": {},
  "pageFunction": "",
  "maxSessionRotations": 10,
  "maxRequestRetries": 3,
  "requestTimeoutSecs": 60,
  "minFileDownloadSpeedKBps": 128,
  "dynamicContentWaitSecs": 10,
  "waitForSelector": "",
  "softWaitForSelector": "",
  "maxScrollHeightPixels": 5000,
  "keepElementsCssSelector": "",
  "htmlTransformer": "readableText",
  "maxResults": 5
#   "maxResults": 9999999
}

# Run the Actor and wait for it to finish
run = client.actor("aYG0l9s7dbB7j3gbS").call(run_input=run_input)

# Fetch and print Actor results from the run's dataset (if there are any)
output = []

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    text = item.get("text", "")

    company_name = extract_company_name(text)

    output.append({
        "url": item.get("url"),
        "company_name": company_name,
        "time_stamp": time_stamp,
        "text": text
    })

COMPANY_PROFILE_PATH = BASE_DIR / "local_storage" / "company_profile.json"

with open(COMPANY_PROFILE_PATH, "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)