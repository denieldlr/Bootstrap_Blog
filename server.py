from flask import Flask, render_template, request
import requests
import smtplib

my_email = "flamesdlreyes@gmail.com"
password = "shdyaoqdoqbpkeyk"

posts = requests.get("https://api.npoint.io/3c431af45cddcb993f3d").json()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html',all_posts=posts)

@app.route("/index.html")
def index():
    return render_template('index.html',all_posts=posts)

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        data = request.form
        with smtplib.SMTP(host="smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(from_addr=my_email,
                                to_addrs=my_email,
                                msg=f"Subject: From DM Blog\n\nName: {data['name']}\nEmail Address: {data['email']}\n"
                                    f"Phone Number: {data['phone']}\nMessage: {data['message']}")
        return render_template("contact.html", msg_sent=True)
    return render_template("contact.html", msg_sent=False)

@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in posts:
        if blog_post["id"] == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)