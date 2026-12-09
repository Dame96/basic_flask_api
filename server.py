from flask import Flask # importing the Flask app class from the flask framework
from flask import make_response, request 

app = Flask(__name__) # instanciating Flask app object, using this file's name.



# Data array/list of objects that will be used in place of database storage for this API.
data = [
    {
        "id": "3b58aade-8415-49dd-88db-8d7bce14932a",
        "first_name": "Tanya",
        "last_name": "Slad",
        "graduation_year": 1996,
        "address": "043 Heath Hill",
        "city": "Dayton",
        "zip": "45426",
        "country": "United States",
        "avatar": "http://dummyimage.com/139x100.png/cc0000/ffffff",
    },
    {
        "id": "d64efd92-ca8e-40da-b234-47e6403eb167",
        "first_name": "Ferdy",
        "last_name": "Garrow",
        "graduation_year": 1970,
        "address": "10 Wayridge Terrace",
        "city": "North Little Rock",
        "zip": "72199",
        "country": "United States",
        "avatar": "http://dummyimage.com/148x100.png/dddddd/000000",
    },
    {
        "id": "66c09925-589a-43b6-9a5d-d1601cf53287",
        "first_name": "Lilla",
        "last_name": "Aupol",
        "graduation_year": 1985,
        "address": "637 Carey Pass",
        "city": "Gainesville",
        "zip": "32627",
        "country": "United States",
        "avatar": "http://dummyimage.com/174x100.png/ff4444/ffffff",
    },
    {
        "id": "0dd63e57-0b5f-44bc-94ae-5c1b4947cb49",
        "first_name": "Abdel",
        "last_name": "Duke",
        "graduation_year": 1995,
        "address": "2 Lake View Point",
        "city": "Shreveport",
        "zip": "71105",
        "country": "United States",
        "avatar": "http://dummyimage.com/145x100.png/dddddd/000000",
    },
    {
        "id": "a3d8adba-4c20-495f-b4c4-f7de8b9cfb15",
        "first_name": "Corby",
        "last_name": "Tettley",
        "graduation_year": 1984,
        "address": "90329 Amoth Drive",
        "city": "Boulder",
        "zip": "80305",
        "country": "United States",
        "avatar": "http://dummyimage.com/198x100.png/cc0000/ffffff",
    }
]



# Defining a route for the root URL:
@app.route("/")
def index():
    # basic function that handles request to the root URL.
    
    return "Hello, world! Welcome to my Flask API!", 200 


# Route that returns no content due to the error code.
@app.route("/no_content")
def no_content():

    return ("No Content", 204)



# Route for explicit response 
@app.route("/exp")
def index_explicit():

    resp = make_response({"message": "Explicit response using make_response() method."})
    resp.status_code = 200

    return resp 



@app.route("/data")
def get_data():

    try:
        # Check if the data exist and has a length greater than 0
        if data and len(data) > 0:
            # Return a JSON response with a message indicating the legnth of the data.
            return {"messsage": f"Data of {len(data)} found.", "data": data}, 200

        else:
            # If data is empty return a JSON response with a 500 internal server error status code.
            return {"message": "Data is empty."}, 500

    except NameError:
        # Hanldes the case where "data" is not defined.
        # Returns a JSON response with a 404 Not Found status code.
        return {"message": "Data not found."}, 404 




@app.route("/name_search")
def name_search():

    # Get the "q" value passed in the query params of the URL.
    first_name = request.args.get("q")

    # if there is no "q" value present in the query params, return Bad Request status code.
    if not first_name:
        return {"message": "Missing 'q' input parameter"}, 400

    # if the "q" value is present but its the incorrect data type or an empyt string, return message with the unproceessable content status code.
    if first_name.strip() == "" or first_name.isdigit():
        return {"message": "Invalid input parameter type"}, 422 

    # Loop through the person objects in the array, if a first name matches the value return the person with a OK status code.
    for person in data:
        if person["first_name"].lower() == first_name.lower():
            return {"message": "Successful, Person found!", 
                    "person": person}, 200
        
    
    return {"message": "Person not found. Please try another name!"}, 404 




@app.route("/count")
def count_data():

    # Route handler that returns the numbers of items in the data list with OK stats code.
    return {"message": f"There are {len(data)} items in the data list."}, 200



@app.route("/person/<uuid:uuid>")
def find_by_uuid(uuid):

    # Loop through data list and return person with uuid that matches what was passed in and OK status code.
    for person in data:
        if person["id"] == str(uuid):
            return {"message": "Person Found!", "person": person}, 200

    # After looping through, if no person was found return a message with the Not Found status code.
    return {"message": "Person not found. Please try again"}, 404 



@app.route("/person/<uuid:uuid>", methods=['GET', 'DELETE'])
def delete_by_uuid(uuid):

    # Loop through the data list of objects and delete the person who's id matches the uuid that was passed in.
    for person in data:
        if person["id"] == str(uuid):
            data.remove(person)

            return {"message": f"Person {uuid} deleted from the list.", "data": data}, 200

    # if the person is not found return a message stating that with the Not Found error code.
    return {"message": "Person not found."}, 404 




@app.route("/person", methods=['GET', 'POST'])
def create_person():

    # parse the JSON data an store the in the new_person dictionary
    new_person = request.get_json()

    # if no data was sent in the request, return a message with the unprocessable content status code.
    if not new_person:
        return {"message": "Invalid input, no data provided."}, 422

    # Add the new person to data list of people.
    try:
        data.append(new_person)
    except NameError:
        return {"messsage": "data not defined"}, 500

    # Return a message indicating success with a Resource Created status code.
    return {"message": f" New person: {new_person['id']} added to the data list."}, 201



# Application Level Error Handlers.

# Global Not Found Error Handler
@app.errorhandler(404)
def api_not_found(ero):

    return {"message": "API not found."}, 404 

# Global hanlder for any unhandled Exception raised anywhere the app. Returning a 500 Internal Server Error response with the error message.
@app.errorhandler(500)
def server_error(error):

    return {"message": "An unexpected error occurred."}, 500






    





