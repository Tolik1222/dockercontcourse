import random
from flask import Flask

app = Flask(__name__)

IMAGES = [
    (
        "https://upload.wikimedia.org/wikipedia/commons/0/00/Sierra_Nevada_red_fox_1_%28cropped%29.jpg",
        "Руда лисиця в горах Сьєрра-Невада",
    ),
    (
        "https://upload.wikimedia.org/wikipedia/commons/6/62/Red-fox-laying-grass-forest_-_West_Virginia_-_ForestWander.jpg",
        "Лисиця у лісовій траві",
    ),
    (
        "https://upload.wikimedia.org/wikipedia/commons/b/b7/Sierra_Nevada_Red_Fox%2C_Lassen_Volcanic_National_Park-_Keith_Slausen_USFS_2002.jpg",
        "Руда лисиця у національному парку Лассен",
    ),
]


@app.route("/")
def random_image():
    url, caption = random.choice(IMAGES)
    return f"""<!doctype html>
<html lang="uk">
<head>
  <meta charset="utf-8">
  <title>Випадкове зображення</title>
  <style>
    body {{
      font-family: sans-serif;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-height: 100vh;
      margin: 0;
      padding: 16px;
      background: #f4f6f8;
      color: #1f2937;
    }}
    img {{
      max-width: min(900px, 100%);
      max-height: 75vh;
      border-radius: 10px;
      box-shadow: 0 6px 24px rgba(0, 0, 0, 0.12);
    }}
    p {{
      margin: 12px 0;
      font-size: 1rem;
    }}
    a {{
      padding: 8px 16px;
      background: #2563eb;
      color: #fff;
      text-decoration: none;
      border-radius: 6px;
    }}
    a:hover {{
      background: #1d4ed8;
    }}
  </style>
</head>
<body>
  <img src="{url}" alt="{caption}">
  <p>{caption}</p>
  <a href="/">Показати інше зображення</a>
</body>
</html>"""


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

