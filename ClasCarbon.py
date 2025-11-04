from flask import Flask,jsonify,request
from carbon import minCarbon
from flask_cors import CORS
app = Flask(__name__)
CORS(app)


listaCarbon = []


nuevoCarbon = minCarbon("C_ter","termico",10,59000000)
nuevoCarbon2 = minCarbon("C_bv","bajoVolatil",3,10000000)
nuevoCarbon3 = minCarbon("C_mv","medioVolatil",2,5000000)
nuevoCarbon4 = minCarbon("C_av","altoVolatil",3,19000000)
nuevoCarbon5 = minCarbon("C_co","coque",2,30000000)
listaCarbon.append(nuevoCarbon.to_json())
listaCarbon.append(nuevoCarbon2.to_json())
listaCarbon.append(nuevoCarbon3.to_json())
listaCarbon.append(nuevoCarbon4.to_json())
listaCarbon.append(nuevoCarbon5.to_json())
print(listaCarbon)

@app.route("/carbon",methods=["GET"])
def obtenerCarbon():
    return jsonify(listaCarbon)

if __name__ == "__main__":
        app.run(debug=True)