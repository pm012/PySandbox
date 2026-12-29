from flask import Flask
import pandas as pd

app = Flask(__name__)

data = {
    "Name":["Serhii", "Alex", "Danylo",
            "Kateryna", "Viktor"],
    "Maths": [85, 92, 68, 99, 75],
    "Science": [83, 73, 58, 66, 99],
    "English": [90, 56, 88, 45, 89]
}

df = pd.DataFrame(data)

subs = ["Maths", "Science", "English"]

df["Total"] = df[subs].sum(axis=1)
df["Percent"] = (df["Total"]/3).round(2)

@app.route("/")
def home():
    return df.to_html(index=False)

@app.route("/toppers")
def toppers():
    top = df[df["Percent"] >= 80 ]
    return top.to_html(index=False)

@app.route("/stats")
def stats():
    avg = df[subs].mean().round(2)
    return avg.to_frame("Avg").to_html()

@app.route("/student/<name>")
def student(name):
    row = df[df["Name"]==name.title()]
    if row.empty:
        return "student not found"
    return row.to_html(index = False)


app.run(debug = True)

