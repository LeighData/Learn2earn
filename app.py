from flask import Flask
app = Flask(__name__)

my_name = "Leigh"
my_fav_food = "Pounded Yam"

@app.route("/")
def home():
    return f"My name is {my_name} <br> I love {my_fav_food} <br> Welcome to Learn2Earn!"

if __name__ == "__main__":
    app.run(debug=True)