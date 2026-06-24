from flask import Flask, jsonify
from peewee import *
from flask_restful import Resource, Api, reqparse
import requests

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('../DB-B.db')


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
    return "MS3 Server Ready"


class CAR(Resource):

# ======================
# READ
# ======================
    def get(self):

        rows = TBCarsWeb.select()

        datas=[]

        for row in rows:

            datas.append({

                "id":row.id,
                "carname":row.carname,
                "carbrand":row.carbrand,
                "carmodel":row.carmodel,
                "carprice":row.carprice,
                "description":row.description

            })

        return jsonify(datas)


# ======================
# CREATE
# ======================
    def post(self):

        parser=reqparse.RequestParser()

        parser.add_argument('carname')
        parser.add_argument('carbrand')
        parser.add_argument('carmodel')
        parser.add_argument('carprice')
        parser.add_argument('description')

        data=parser.parse_args()

        cek=TBCarsWeb.select().where(
            TBCarsWeb.carname==data['carname']
        )

        if cek.count()==0:

            TBCarsWeb.create(

                carname=data['carname'],
                carbrand=data['carbrand'],
                carmodel=data['carmodel'],
                carprice=data['carprice'],
                description=data['description']

            )

        rows=TBCarsWeb.select()

        datas=[]

        for row in rows:

            datas.append({

                "id":row.id,
                "carname":row.carname,
                "carbrand":row.carbrand,
                "carmodel":row.carmodel,
                "carprice":row.carprice,
                "description":row.description

            })

        return jsonify(datas)


# ======================
# UPDATE
# ======================
    def put(self):

        parser=reqparse.RequestParser()

        parser.add_argument('oldname')
        parser.add_argument('carname')
        parser.add_argument('carbrand')
        parser.add_argument('carmodel')
        parser.add_argument('carprice')

        data=parser.parse_args()

        update=TBCarsWeb.update(

            carname=data['carname'],
            carbrand=data['carbrand'],
            carmodel=data['carmodel'],
            carprice=data['carprice']

        ).where(

            TBCarsWeb.carname==data['oldname']

        )

        update.execute()

        rows=TBCarsWeb.select()

        datas=[]

        for row in rows:

            datas.append({

                "id":row.id,
                "carname":row.carname,
                "carbrand":row.carbrand,
                "carmodel":row.carmodel,
                "carprice":row.carprice,
                "description":row.description

            })

        return jsonify(datas)


# ======================
# DELETE
# ======================
    def delete(self):

        parser=reqparse.RequestParser()

        parser.add_argument('carname')

        data=parser.parse_args()

        hapus=TBCarsWeb.delete().where(

            TBCarsWeb.carname==data['carname']

        )

        hapus.execute()

        rows=TBCarsWeb.select()

        datas=[]

        for row in rows:

            datas.append({

                "id":row.id,
                "carname":row.carname,
                "carbrand":row.carbrand,
                "carmodel":row.carmodel,
                "carprice":row.carprice,
                "description":row.description

            })

        return jsonify(datas)


api.add_resource(
    CAR,
    '/cars/',
    endpoint='cars'
)


if __name__=='__main__':

    create_tables()

    app.run(
        host='0.0.0.0',
        port=5053,
        debug=True
    )