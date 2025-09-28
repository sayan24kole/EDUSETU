import os

def generate_card(name, img, link):
    return f"""
        <div class="card">
            <img src="{img}" alt="{name}">
            <h3>{name}</h3>
            <a href="{link}" target="_blank">View Profile</a>
        </div>
    """

def generate_html_start():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Mentorship Center</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #121212;
                color: #fff;
                margin: 0;
                padding: 20px;
            }
            h1 {
                text-align: center;
                margin-bottom: 30px;
            }
            .container {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 20px;
            }
            .card {
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                -webkit-backdrop-filter: blur(10px);
                border-radius: 12px;
                border: 1px solid rgba(255, 255, 255, 0.2);
                width: 250px;
                padding: 20px;
                text-align: center;
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            .card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 20px rgba(0,0,0,0.4);
            }
            .card img {
                width: 100px;
                height: 100px;
                border-radius: 50%;
                object-fit: cover;
                margin-bottom: 15px;
            }
            .card a {
                display: inline-block;
                margin-top: 10px;
                padding: 8px 12px;
                background: #0077b5;
                color: #fff;
                text-decoration: none;
                border-radius: 6px;
                font-size: 14px;
                transition: background 0.3s ease;
            }
            .card a:hover {
                background: #005582;
            }
        </style>
    </head>
    <body>
        <h1>Our Mentors</h1>
        <div class="container">
    """

def generate_html_end():
    return """
        </div>
    </body>
    </html>
    """

def main():
    n = int(input("Enter number of mentors to add: "))
    cards = ""
    for i in range(n):
        print(f"\nEnter details for mentor {i+1}:")
        name = input("Name: ")
        img = input("Image URL (or path): ")
        link = input("Profile/LinkedIn link: ")
        cards += generate_card(name, img, link)

    # If file doesn't exist, create fresh with header + footer
    if not os.path.exists("mentors.html"):
        with open("mentors.html", "w", encoding="utf-8") as f:
            f.write(generate_html_start() + cards + generate_html_end())
    else:
        # Insert new cards before closing tags
        with open("mentors.html", "r", encoding="utf-8") as f:
            content = f.read()
        updated = content.replace("</div>\n    </body>", cards + "\n        </div>\n    </body>")
        with open("mentors.html", "w", encoding="utf-8") as f:
            f.write(updated)

    print("mentors.html updated successfully!")

if __name__ == "__main__":
    main()
