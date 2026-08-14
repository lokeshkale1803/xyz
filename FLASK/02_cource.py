from flask import Flask,render_template # we have added the render_template additional

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template(imp.html )

@app.route("contact")
def hello_world():
    return render_template(contact.html )
@app.route("About")
def hello_world():
    return render_template(about.html )
@app.route("Home")
def hello_world():
    return render_template(home.html )

app.run(debug=True)