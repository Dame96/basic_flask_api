from flask import Flask # importing the Flask app class from the flask framework
from flask import make_response 

app = Flask(__name__) # instanciating Flask app object, using this file's name.


# Defining a route for the root URL:
@app.route("/")
def index():
    # basic function that handles request to the root URL.
    
    return "Hello, world! Welcome to my basic API!", 200 



@app.route("/no_content")
def no_content():

    return ("No Content", 204)




@app.route("/exp")
def index_explicit():

    resp = make_response({"message": "Explicit response using make_response() method."})
    resp.status_code = 200

    return resp 



