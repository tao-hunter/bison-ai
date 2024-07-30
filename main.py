import functions_framework
from flask import jsonify

from bison import process_single_address
import os 
import hashlib

GOOGLE_MAP_API_KEY = os.getenv("GOOGLE_MAP_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GENTRACE_API_KEY=os.getenv("GENTRACE_API_KEY")
GENTRACE_SLUG="bison-property-evaluator"
MD5_STR=os.getenv("MD5_STR", "thisisbisonaifromzapier")

@functions_framework.http
def infer(request):
    request_json = request.get_json(silent=True)
    request_args = request.args
    
    if "key" not in request_args or request_args["key"] == "":
        return jsonify({})
    result = hashlib.md5(MD5_STR.encode()).hexdigest()
    
    if request_args["key"] != result:
        return jsonify({})
    
    if request_json and "name" in request_json:
        name = request_json["name"]
    elif request_args and "name" in request_args:
        name = request_args["name"]
    else:
        name = "World"
    
    if request_args['address']:
        add = request_args["address"]
        print(f"found an address : {add}")
        processed = process_single_address(add)
        print (f"response from processing : {processed}")
        return jsonify(processed)

    return jsonify({})