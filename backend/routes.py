from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    """Returns the list of all pictures"""
    return jsonify(data), 200

######################################################################
# GET A PICTURE BY ID
######################################################################
@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    """
    Iterate through the 'data' list to find a dictionary with the matching ID.
    """
    for picture in data:
        if picture.get("id") == id:
            return jsonify(picture), 200
            
    return jsonify({"message": "Picture not found"}), 404


######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    """
    Extracts picture data from request body and appends it to data list.
    Returns 302 if the ID already exists.
    """
    new_picture = request.get_json()
    
    for picture in data:
        if picture.get("id") == new_picture.get("id"):
            return (
                jsonify({"Message": f"picture with id {new_picture['id']} already present"}),
                302,
            )

    data.append(new_picture)
    return jsonify(new_picture), 201

######################################################################
# UPDATE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    """
    Finds a picture by ID and updates its data with the request body.
    """
    new_data = request.get_json()

    for i, picture in enumerate(data):
        if picture.get("id") == id:
            data[i] = new_data
            return jsonify(new_data), 200

    return jsonify({"message": "picture not found"}), 404

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    """
    Finds a picture by ID and removes it from the data list.
    """
    for i, picture in enumerate(data):
        if picture.get("id") == id:
            data.pop(i)
            
            return "", 204

    return jsonify({"message": "picture not found"}), 404