from flask import Flask, render_template, redirect, url_for, request, session
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NUTRI_APP_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")

if not API_KEY:
    raise RuntimeError("NUTRI_APP_KEY is not set in environment variables.")

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set in environment variables.")

app = Flask(__name__)
app.secret_key = SECRET_KEY

URL = "https://api.calorieninjas.com/v1/nutrition"

HEADERS = {
    'X-Api-Key': API_KEY
}


@app.route("/", methods=["POST", "GET"])
def home():
    if request.method == "POST":
        user_query = request.form.get("nutrition", "").strip()

        if not user_query:
            session["error"] = "Please enter a food."
            return redirect(url_for('home'))

        if len(user_query) > 1500:
            session["error"] = "Input is too long."
            return redirect(url_for('home'))

        return redirect(url_for('home', nutrition=user_query))

    error = session.pop("error", None)
    items = None
    user_query = request.args.get("nutrition", "").strip()

    if user_query:
        params = {
            "query": user_query
        }

        try:
            response = requests.get(URL, params=params, headers=HEADERS, timeout=5)
            response.raise_for_status()

        except requests.exceptions.Timeout:
            session["error"] = "The request took too long. Please try again."
            return redirect(url_for('home'))

        except requests.exceptions.RequestException:
            session["error"] = "Something went wrong while contacting the nutrition service."
            return redirect(url_for('home'))

        else:
            nutrition_data = response.json()
            items = nutrition_data.get("items")

            if items is None:
                session["error"] = "Unexpected response from the nutrition service."
                return redirect(url_for('home'))

            if not items:
                session["error"] = "We couldn't find any nutrition data for that."
                return redirect(url_for('home'))

    return render_template("index.html", items=items, error=error)


if __name__ == "__main__":
    app.run()
