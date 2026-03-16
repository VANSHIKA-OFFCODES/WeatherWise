from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

history = []


API_KEY = "906f0683c2b0e815c0c880a42faa539c"


@app.route("/")
def home():
    return render_template("home.html")



def get_forecast(city):

    url=f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

    res=requests.get(url)
    data=res.json()

    temps=[]
    labels=[]

    for item in data["list"][:5]:
        temps.append(item["main"]["temp"])
        labels.append(item["dt_txt"].split(" ")[0])

    return labels,temps




@app.route("/atmosphere",methods=["GET","POST"])
def atmosphere():

    weather=None
    error=None
    labels=[]
    temps=[]

    if request.method=="POST":

        city=request.form["city"]

        url=f"https://wttr.in/{city}?format=j1"

        response=requests.get(url)
        data=response.json()

        try:

            weather={
                "city":city,
                "temperature":data["current_condition"][0]["temp_C"],
                "humidity":data["current_condition"][0]["humidity"],
                "description":data["current_condition"][0]["weatherDesc"][0]["value"]
            }

            history.append(city)

            labels,temps=get_forecast(city)

        except:
            error="City not found"

    return render_template(
        "index.html",
        weather=weather,
        history=history,
        error=error,
        labels=labels,
        temps=temps
    )

@app.route("/map")
def map_page():
    return render_template("map.html")




@app.route("/assistant")
def assistant():
    return render_template("assistant.html")




@app.route("/location_weather")
def location_weather():

    lat=request.args.get("lat")
    lon=request.args.get("lon")

    url=f"https://wttr.in/{lat},{lon}?format=j1"

    data=requests.get(url).json()

    weather={
        "city":"Your Location",
        "temperature":data["current_condition"][0]["temp_C"],
        "humidity":data["current_condition"][0]["humidity"],
        "description":data["current_condition"][0]["weatherDesc"][0]["value"]
    }

    return jsonify(weather)




@app.route("/map_weather")
def map_weather():

    lat=request.args.get("lat")
    lon=request.args.get("lon")

    url=f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"

    data=requests.get(url).json()

    return jsonify({
        "city":data["name"],
        "temp":data["main"]["temp"],
        "humidity":data["main"]["humidity"],
        "desc":data["weather"][0]["description"]
    })



# CHATBOT
@app.route("/chatbot",methods=["POST"])
def chatbot():

    user_msg=request.json["message"].lower()

    if "rain" in user_msg:
        reply="Carry an umbrella and waterproof shoes."

    elif "hot" in user_msg:
        reply="Stay hydrated and avoid peak afternoon heat."

    elif "cold" in user_msg:
        reply="Wear warm layers and avoid cold winds."

    elif "weather" in user_msg:
        reply="You can check live weather in the Atmosphere section."

    else:
        reply="I'm WeatherWise assistant. Ask me about weather tips."

    return jsonify({"reply":reply})



if __name__=="__main__":
    app.run(debug=True)