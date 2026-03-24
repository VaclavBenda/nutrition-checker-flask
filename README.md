# Nutrition Checker (Flask API Project)

A simple Flask web application that allows users to search for foods and meals and view their nutritional values such as calories, protein, carbohydrates, and fats.

---

## Preview

<img src="assets/preview.png" alt="preview image" width="800">

---

## Overview

This project is a web application built with Flask that integrates with a public nutrition API.

Users can enter food queries such as:
- `200g chicken breast`
- `1 cup rice`
- `pizza`

The application sends a request to the API and displays detailed nutritional information in a clean and simple interface.

---

## Features

- Search for foods and meals with natural input (e.g. grams, cups, oz)
- Display key nutritional values:
    - calories
    - protein
    - carbohydrates
    - fats
- Support for multiple food items in a single query
- Clean and responsive UI using Bootstrap
- Input validation and user-friendly error messages
- Handles API errors and unexpected responses

---

## Tech Stack

- Python
- Flask
- HTML / Jinja
- Bootstrap
- Requests
- python-dotenv

---

## Project Structure

```
Nutrition Checker (Flask API Project)
│
├── assets/
│   └── preview.png
│
├── templates/
│   └── index.html
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## What I Practiced

- Working with REST APIs and handling HTTP requests
- Error handling for user input, API requests, and environment configuration
- Using Flask for routing and rendering templates
- Passing dynamic data to templates using Jinja
- Managing user feedback with session-based messages

---

## How to Run

1. Clone the repository
2. Install dependencies `pip install -r requirements.txt`
3. Create a `.env` file in the root directory:
```
SECRET_KEY=your_secret_key 
NUTRI_APP_KEY=your_api_key
```
4. Run the application `python main.py`
5. Open your browser and go to: `http://127.0.0.1:5000`

---

## Future Improvements

- Add a database to store search history
- Improve UI with better layout and components
- Add loading state while fetching data from API
- Support unit conversions (e.g. grams <-> cups)
- Deploy the application (e.g. Render / Railway)