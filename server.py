from io import BytesIO
from flask import Flask, jsonify, render_template, request, send_file
import requests, os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("NASA_API_KEY")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/apod")
def get_apod():

    date = request.args.get("date")

    url = "https://api.nasa.gov/planetary/apod"
    params = {"api_key": API_KEY}
    
    if(date):
        params["date"] = date
    
    response = requests.get(url, params=params)
    data = response.json()

    return jsonify({
        "title": data.get("title"),
        "date": data.get("date"),
        "explanation": data.get("explanation"),
        "url": data.get("url"),
        "media_type": data.get("media_type")
    })

@app.route("/download")
def download():
    image_url = request.args.get("url")
    if not image_url:
        return "No image URL provided", 400
    
    # fetching
    response = requests.get(image_url)
    if response.status_code != 200:
        return "Error fetching image", 500
    
    # filename from url
    filename = os.path.basename(image_url)
    if not filename.lower().endswith(('.jpg', '.png', '.jpeg')):
        filename += ".jpg"

    # file to atchm
    return send_file(
        BytesIO(response.content),
        as_attachment=True,
        download_name=filename,
        mimetype=response.headers.get("Content-Type", "image/jpeg")
    )

if __name__ == "__main__":
    app.run(debug=True)
