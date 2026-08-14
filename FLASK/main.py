#step 1 go to the flask mininal app website form that get below code 
#step 2 then create a idnex.html file and doc and here return render_template("Files name")


from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")
app.run(debug=True)