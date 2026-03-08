from flask import Flask, request, Response
from geopy.distance import geodesic
import json

app = Flask(__name__)

# تحميل بيانات الفروع
with open("branches.json", "r", encoding="utf-8") as f:
    branches = json.load(f)

@app.route("/")
def home():
    return "أهلاً! استخدم /nearest-branch?lat=LAT&lon=LON لتعرف أقرب فرع"

@app.route("/nearest-branch")
def nearest_branch():
    try:
        lat = float(request.args.get("lat"))
        lon = float(request.args.get("lon"))
    except (TypeError, ValueError):
        return Response(json.dumps({"error": "يرجى إرسال lat و lon صحيحين"}, ensure_ascii=False), mimetype='application/json'), 400

    user_location = (lat, lon)

    closest_branch = None
    min_distance = float("inf")

    for branch in branches:
        branch_location = (branch["lat"], branch["lon"])
        distance = geodesic(user_location, branch_location).km
        if distance < min_distance:
            min_distance = distance
            closest_branch = branch

    response = {
        "branch": closest_branch["name"],
        "distance_km": round(min_distance, 2)
    }
    return Response(json.dumps(response, ensure_ascii=False), mimetype='application/json')

if __name__ == "__main__":
    app.run(debug=True)