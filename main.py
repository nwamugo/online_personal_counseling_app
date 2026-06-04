from flask import Flask, json
import toml
from converter.date_converter import DateConverter

app = Flask(__name__, template_folder='pages')
app.config.from_file("config.toml", toml.load)
# app.config.from_file("config.json", load=json.load)
# app.config.from_pyfile('config.py')

app.url_map.converters['date'] = DateConverter

@app.route('/', methods = ['GET'])
def index():
    return "This is an online personal counselling system (OPCS)"

import views.certificates
from views.contract import ContractView, DeleteContractByPIDView, ListUnpaidContractView

app.add_url_rule('/certificate/terminate/<string:counselor>/<date:effective_date>/<string:patient>', 'show_honor_dismissal', views.certificates.show_honor_dismissal)
app.add_url_rule('/contract/patient/add/form', view_func=ContractView.as_view('contract-view'))
app.add_url_rule('/contract/patient/delete', view_func=DeleteContractByPIDView.as_view('delete-contract-view'))
app.add_url_rule('/contract/unpaid/patients', view_func=ListUnpaidContractView.as_view('list-unpaid-view'))

if __name__ == '__main__':
    app.run(debug=True)