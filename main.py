from bs4 import BeautifulSoup
import datetime as dt
import requests
import smtplib
import os

MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")

now = dt.datetime.now()
weekday = now.weekday()
if weekday in range(0, 5):

    headers = {"User-Agent": "Mozilla/5.0 (compatible; HN-bot/1.0)"}
    response = requests.get("https://news.ycombinator.com/news", headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.select(".titleline > a")
    upvotes = [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_="score")]

    article_texts = []
    article_links = []

    for link in links:
        article_texts.append(link.get_text())
        article_links.append(link.get("href"))

    max_votes = max(upvotes)
    max_votes_index = upvotes.index(max_votes)
    top_article = article_texts[max_votes_index]
    top_article_link = article_links[max_votes_index]
    top_article_votes = upvotes[max_votes_index]

    email_body = f"""
    {top_article}
    {top_article_link}
    {top_article_votes} votes
    """

    with smtplib.SMTP('smtp.gmail.com', 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg=f"Subject: ycombinator news\n\n{email_body}")
