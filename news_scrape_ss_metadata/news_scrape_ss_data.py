# This imports the selenium library - it lets Python control a web browser
from selenium import webdriver

# This helps us install the Chrome browser driver automatically
from webdriver_manager.chrome import ChromeDriverManager

# This helps us set up Chrome browser
from selenium.webdriver.chrome.service import Service

# This helps us find things on a webpage (like links, buttons, text)
from selenium.webdriver.common.by import By

# This helps us wait for things to load on the page
import time

# This helps us create folders on our computer
import os

# This helps us clean text (remove bad characters from filenames)
import re

# ============================================
# STEP 1: Which website do you want to scrape?
# ============================================
# Type the website URL here
# Example: "https://www.dawn.com"
# Example: "https://dailykawish.com"
WEBSITE_URL = "https://www.dawn.com"

# ============================================
# STEP 2: Create a folder to save screenshots
# ============================================

# Check if "screenshots" folder exists
# If it doesn't exist, create it
if not os.path.exists('screenshots'):
    os.makedirs('screenshots')
    #print("Created screenshots folder")

# ============================================
# STEP 3: Set up Chrome browser
# ============================================

# Install Chrome driver automatically
service = Service(ChromeDriverManager().install())

# Open Chrome browser
driver = webdriver.Chrome(service=service)

# Make browser window full screen
driver.maximize_window()

# ============================================
# STEP 4: Open the news website
# ============================================

# Go to the website
#print("Opening website...")
driver.get(WEBSITE_URL)

# Wait 5 seconds for page to load
time.sleep(10)

# ============================================
# STEP 5: Find all news links on the homepage
# ============================================

# Find all links on the page
# "a" means anchor tag (links in HTML)
all_links = driver.find_elements(By.TAG_NAME, "a")

# Create empty list to store news URLs
news_urls = []

# Go through each link
for link in all_links:
    # Get the URL from the link
    url = link.get_attribute('href')
    
    # Check if URL exists and looks like a news article
    # (contains the website domain)
    if url and WEBSITE_URL in url:
        # Add to our list
        news_urls.append(url)

# Remove duplicate URLs
# set() removes duplicates, list() converts back to list
news_urls = list(set(news_urls))

# Show how many articles we found
print(f"Found {len(news_urls)} news articles")

# ============================================
# STEP 6: Visit each article and take screenshot
# ============================================

# Counter to track progress
count = 0

# Go through each news URL
for url in news_urls:
    
    # Increase counter
    count = count + 1
    
    # Show progress
    print(f"\nArticle {count}/{len(news_urls)}")
    print(f"URL: {url}")
    
    try:
        # Go to the article page
        driver.get(url)
        
        # Wait 3 seconds for page to load
        time.sleep(3)
        
        # Get the page title (article headline)
        # This will be used as the filename
        page_title = driver.title
        
        # Clean the title to make it a valid filename
        # Remove special characters like / \ : * ? " < > |
        clean_title = re.sub(r'[<>:"/\\|?*]', '', page_title)
        
        # Replace spaces with underscores
        clean_title = clean_title.replace(' ', '_')
        
        # Make it shorter (max 80 characters)
        if len(clean_title) > 80:
            clean_title = clean_title[:80]
        
        # Create filename: screenshots/article_name.png
        filename = f"screenshots/{clean_title}.png"
        
        # Take screenshot
        driver.save_screenshot(filename)
        
        # Show success message
        print(f"✓ Saved: {clean_title}.png")
        
    except Exception as e:
        # If any error happens, show it and continue
        print(f"✗ Error: {str(e)}")
        continue

# ============================================
# STEP 7: Close the browser
# ============================================

# Close Chrome browser
driver.quit()

# Show final message
print("\n========================================")
print("ALL DONE!")
print(f"Total screenshots: {count}")
print("Check the 'screenshots' folder")
print("========================================")





# Lines 2-18: Import tools we need (like importing tools from a toolbox)
# Lines 23-24: You type which website you want to scrape (Dawn or Kawish)
# Lines 30-33: Create a folder called "screenshots" where all images will be saved
# Lines 39-44: Open Chrome browser on your computer
# Lines 50-55: Go to the news website and wait for it to load
# Lines 61-62: Find ALL links on the homepage
# Lines 65-66: Create an empty basket to collect news URLs
# Lines 69-77: Look at each link and save it if it's a news article
# Lines 80-81: Remove duplicate links (if same link appears twice)
# Lines 84: Show how many articles we found
# Lines 90-91: Start a counter to track progress
# Lines 94-133: This is the main part:

# Go to each article one by one
# Get the article title
# Clean the title (remove bad characters)
# Take a screenshot
# Save it in screenshots folder
# Name it with the article title


# Lines 139-145: Close browser and show "ALL DONE" message

