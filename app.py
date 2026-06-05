from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return 'EduAccess Prototype Running'

@app.route('/ussd', methods=['POST'])
def ussd():
    return 'CON EduAccess USSD endpoint ready'

if __name__ == '__main__':
    app.run()
