import requests
from bs4 import BeautifulSoup


class ForumParser:

    def get_html(self, url):
        header = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=header)
        return response.text

    def write_html(self, html, fixture_path):
        f = open(fixture_path, "w", encoding="utf-8")
        f.write(html)
        f.close()
        return html

    def parse_page(self, url, fixture_path):
        html = self.get_html(url)
        html = self.write_html(html, fixture_path)
        return self.parse_html(html)

    def parse_html(self, html):
        soup = BeautifulSoup(html, "lxml")
        posts = []
        for post in soup.find_all("div", class_="post"):
            number = post.get("data-num", "")
            if not number.isdigit():
                continue
            author = post.find(class_="post__anon")
            if author is None:
                author = post.find(class_="post__email")
            text = post.find("article", class_="post__message")
            if author is None or text is None:
                continue
            posts.append({
                "id": int(number),
                "name": author.get_text(strip=True),
                "message": text.get_text(" ", strip=True),
            })
        return posts

    def save_to_db(self, parsed_data, repository):
        for post in parsed_data:
            repository.add(post["id"], post["name"], post["message"])
