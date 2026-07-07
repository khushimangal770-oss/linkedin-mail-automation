import os
from dotenv import load_dotenv
load_dotenv()

sender_email = os.getenv("LINKEDIN_EMAIL")
app_password = os.getenv("GMAIL_APP_PASSWORD")

driver.find_element(By.ID, "username").send_keys(os.getenv("LINKEDIN_EMAIL"))
human_delay()
driver.find_element(By.ID, "password").send_keys(os.getenv("LINKEDIN_PASSWORD"))
human_delay()
driver.find_element(By.XPATH, "//button[@type='submit']").click()
human_delay()

search_url = "https://www.linkedin.com/search/results/content/?keywords=Java%20Developer%20Contract"
driver.get(search_url)
human_delay()

posts = driver.find_elements(By.CSS_SELECTOR, "div.feed-shared-update-v2")  # inspect karke confirm karo

for post in posts:
    text = post.text
    emails = extract_emails(text)
    for email in emails:
        print(f"Sending to: {email}")
        send_email(email)
        human_delay()

driver.quit()