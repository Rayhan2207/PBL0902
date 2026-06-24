from flask import Flask, jsonify
from peewee import *
from flask_restful import Resource, Api, reqparse
import requests

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('../DB-A.db')


class BaseModel(Model):
    class Meta:
        database = db


class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()
    description = TextField()


def create_tables():
    with db:
        db.create_tables([TBCarsWeb])


@app.route('/')
def masukkeindeks():
    return "MS2 Server Ready"


class CAR(Resource):

    def get(self):

        rows = TBCarsWeb.select()

        datas = []

        for row in rows:

            datas.append({

                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice,
                'description': row.description

            })

        return jsonify(datas)

    def post(self):

        parser = reqparse.RequestParser()

        parser.add_argument('carname')
        parser.add_argument('carbrand')
        parser.add_argument('carmodel')
        parser.add_argument('carprice')
        parser.add_argument('description')

        data = parser.parse_args()

        # simpan ke DB-A
        TBCarsWeb.create(

            carname=data['carname'],
            carbrand=data['carbrand'],
            carmodel=data['carmodel'],
            carprice=data['carprice'],
            description=data['description']

        )

        # kirim juga ke MS3 → DB-B
        try:

            hasil = requests.post(
                "http://localhost:5053/cars/",
                json=data
            )

            print("STATUS KE MS3 =", hasil.status_code)
            print(hasil.text)

        except Exception as e:

            print("ERROR KIRIM:", e)

        rows = TBCarsWeb.select()

        datas = []

        for row in rows:

            datas.append({

                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice,
                'description': row.description

            })

        return jsonify(datas)


api.add_resource(
    CAR,
    '/cars/',
    endpoint='cars'
)


if __name__ == '__main__':

    create_tables()

    app.run(
        host='0.0.0.0',
        port=5052,
        debug=True
    )