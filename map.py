import requests


def get_lat_lng(api_key, address):
    url = f"https://maps.googleapis.com/maps/api/geocode/json?address={address}&key={api_key}"
    response = requests.get(url)
    data = response.json()

    if data["status"] == "OK":
        latitude = data["results"][0]["geometry"]["location"]["lat"]
        longitude = data["results"][0]["geometry"]["location"]["lng"]
        return latitude, longitude
    else:
        print(f"Error geocoding address {address}: {data['status']}")
        return None, None


<<<<<<< HEAD
def generate_static_map_url(
    api_key, latitude, longitude, zoom=15, size="600x400", map_type="satellite"
):
    return f"https://maps.googleapis.com/maps/api/staticmap?center={latitude},{longitude}&zoom={zoom}&size={size}&key={api_key}&map_type={map_type}"
=======
def generate_static_map_url(api_key, latitude, longitude, zoom=17, size="600x400"):
    return f"https://maps.googleapis.com/maps/api/staticmap?center={latitude},{longitude}&zoom={zoom}&size={size}&key={api_key}&maptype=satellite&markers=color:red%7Clabel:S%7C{latitude},{longitude}&scale=2"
>>>>>>> 5dd8cf3 (working with basic and bad security)
