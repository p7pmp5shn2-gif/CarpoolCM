from flask import Flask, render_template, request

app = Flask(__name__)

# Sample rides
rides = [
    {
        "id": 1,
        "from": "Douala",
        "to": "Yaounde",
        "date": "2026-08-25",
        "time": "8:00 AM",
        "vehicle": "Toyota Corolla",
        "seats": 3,
        "price": "5,000 FCFA"
    }
]


@app.route("/")
def home():
    return render_template("index.html", rides=rides)


@app.route("/search", methods=["POST"])
def search():
    from_location = request.form.get("from")
    to_location = request.form.get("to")
    travel_date = request.form.get("date")

    matching_rides = []

    for ride in rides:
        if (
            ride["from"].lower() == from_location.lower()
            and ride["to"].lower() == to_location.lower()
            and ride["date"] == travel_date
        ):
            matching_rides.append(ride)

    return render_template(
        "index.html",
        rides=matching_rides,
        searched=True,
        from_location=from_location,
        to_location=to_location,
        travel_date=travel_date
    )


@app.route("/request-ride/<int:ride_id>", methods=["POST"])
def request_ride(ride_id):
    ride = next((r for r in rides if r["id"] == ride_id), None)

    if ride:
        return render_template(
            "index.html",
            rides=rides,
            success="Ride successfully ordered!",
            ordered_ride=ride
        )

    return render_template(
        "index.html",
        rides=rides,
        error="Ride not found."
    )


@app.route("/post-ride", methods=["GET", "POST"])
def post_ride():
    if request.method == "POST":
        new_ride = {
            "id": len(rides) + 1,
            "from": request.form.get("from"),
            "to": request.form.get("to"),
            "date": request.form.get("date"),
            "time": request.form.get("time"),
            "vehicle": request.form.get("vehicle"),
            "seats": int(request.form.get("seats")),
            "price": request.form.get("price") + " FCFA"
        }

        rides.append(new_ride)

        return render_template(
            "post_ride.html",
            success="Ride successfully posted!"
        )

    return render_template("post_ride.html")


if __name__ == "__main__":
    app.run(debug=True)